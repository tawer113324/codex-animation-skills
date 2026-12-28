#!/usr/bin/env python3
"""Set up a local render kit, or check it without installing anything."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.request

sys.dont_write_bytecode = True
from kit.runtime import BIN, EXE, KIT, MODULES, VENV_PY, configure, missing

MODELS = KIT / "models"
ASR = "sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8"
COMPONENTS = ("tokens.txt", "encoder.int8.onnx", "decoder.int8.onnx", "joiner.int8.onnx")
TTS = ("kokoro-v1.0.onnx", "voices-v1.0.bin")


def run(*cmd):
    subprocess.run([str(s) for s in cmd], cwd=KIT, check=True)


def install_encoder():
    if shutil.which("ffmpeg"):
        return
    BIN.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=KIT) as tmp:
        try:
            import imageio_ffmpeg
        except ImportError:
            run(sys.executable, "-m", "pip", "install", "--target", tmp,
                "--only-binary=:all:", "--no-deps", "imageio-ffmpeg==0.6.0")
            sys.path.insert(0, tmp)
            import imageio_ffmpeg
        src = Path(imageio_ffmpeg.get_ffmpeg_exe()).resolve()
        target = BIN / ("ffmpeg" + EXE)
        shutil.copy2(src, target)
        target.chmod(target.stat().st_mode | 0o100)


def install_video():
    npm = shutil.which("npm.cmd" if os.name == "nt" else "npm")
    if not npm:
        sys.exit("Install Node.js with npm first.")
    run(npm, "ci", "--ignore-scripts", "--no-audit", "--no-fund")
    if os.name != "nt":
        for path in (MODULES / "@ffprobe-installer").glob("*/ffprobe"):
            if path.is_file():
                path.chmod(path.stat().st_mode | 0o100)
    configure()
    install_encoder()
    if os.environ["ANIM_BROWSER"] == "bundled":
        run("node", MODULES / "playwright/cli.js", "install", "chromium", "--only-shell")


def download(url, target):
    if target.is_file() and target.stat().st_size:
        return
    print("Downloading", target.name, flush=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        file = Path(tmp) / "download"
        with urllib.request.urlopen(url, timeout=100) as response, file.open("wb") as stream:
            shutil.copyfileobj(response, stream)
            size = response.headers.get("Content-Length")
            if not stream.tell() or (size and stream.tell() != int(size)):
                raise IOError("Incomplete download of " + target.name)
        file.replace(target)


def install_mix():
    if not VENV_PY.exists():
        run(sys.executable, "-m", "venv", KIT / ".venv")
    run(VENV_PY, "-m", "pip", "install", "numpy", "scipy")


def install_voice():
    if not (3, 10) <= sys.version_info[:2] <= (3, 13):
        sys.exit("Run setup.py --voice with Python 3.10 to 3.13.")
    install_mix()
    run(VENV_PY, "-m", "pip", "install", "soundfile", "kokoro-onnx", "sherpa-onnx")
    MODELS.mkdir(exist_ok=True)
    for name in TTS:
        download("https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/" + name,
                 MODELS / name)
    folder = MODELS / ASR
    folder.mkdir(exist_ok=True)
    if not all((folder / f).is_file() for f in COMPONENTS):
        with tempfile.TemporaryDirectory(dir=MODELS) as tmp:
            archive = Path(tmp) / "asr.tar.bz2"
            download("https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/" + ASR + ".tar.bz2", archive)
            with tarfile.open(archive, "r|bz2") as tf:
                for entry in tf:
                    name = Path(entry.name).name
                    if name in COMPONENTS and entry.isfile():
                        with tf.extractfile(entry) as src, (Path(tmp) / name).open("wb") as dst:
                            shutil.copyfileobj(src, dst)
            for name in COMPONENTS:
                (Path(tmp) / name).replace(folder / name)


def check(voice=False):
    fail = missing()
    if fail:
        sys.exit("Missing " + ", ".join(fail) + ". Run python scripts/setup.py.")
    for tool in ("ffmpeg", "ffprobe"):
        version = subprocess.check_output([tool, "-version"], cwd=KIT, text=True, errors="replace")
        print(version.splitlines()[0])
    run("node", "-e", """
        const {chromium} = require('playwright');
        const b = process.env.ANIM_BROWSER;
        const opts = b === 'bundled' ? {} : require('node:path').isAbsolute(b) ? {executablePath:b} : {channel:b};
        if (process.env.GL === 'swiftshader') opts.args = ['--use-angle=swiftshader','--enable-unsafe-swiftshader'];
        chromium.launch(opts).then(async browser => {
          try {
            const page = await browser.newPage();
            console.log(process.version, b, browser.version(), 'WebGL2:',
              await page.evaluate(() => !!document.createElement('canvas').getContext('webgl2')));
          } finally { await browser.close(); }
        }).catch(e => { console.error(e.message); process.exitCode = 1; });
    """)
    if voice:
        files = [VENV_PY, *(MODELS / f for f in TTS), *(MODELS / ASR / f for f in COMPONENTS)]
        if any(not f.is_file() or not f.stat().st_size for f in files):
            sys.exit("Voice files missing. Run python scripts/setup.py --voice.")
        run(VENV_PY, "-c", "import numpy, scipy, soundfile, kokoro_onnx, sherpa_onnx")
    print("Ready.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check executables and launch a blank headless browser")
    parser.add_argument("--voice", action="store_true", help="Include optional English TTS and speech timing models (~1 GB)")
    parser.add_argument("--mix", action="store_true", help="Install only the optional music and effects dependencies")
    args = parser.parse_args()
    configure()
    if not shutil.which("node"):
        sys.exit("Install Node.js 18+ with npm first.")
    if not args.check:
        if not (args.voice or args.mix) or missing():
            install_video()
        if args.voice:
            install_voice()
        elif args.mix:
            install_mix()
    if args.mix:
        run(VENV_PY if VENV_PY.exists() else sys.executable, "-c", "from scipy import signal; from scipy.io import wavfile; import numpy")
    check(args.voice)
