#!/usr/bin/env python3
"""Create, dub, preview or render an editable explainer project."""
import argparse
import concurrent.futures
import importlib.util
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True

ROOT = Path(__file__).resolve().parents[1]
KIT = ROOT / "scripts" / "kit"
STYLES = ROOT / "assets" / "styles"
TOOLS = STYLES / "stick-figure" / "engine" / "tools"
VPY = KIT / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def run(*cmd, **options):
    return subprocess.run([str(x) for x in cmd], check=True, **options)


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def write(path, data):
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def init(args):
    style = args.style.replace("zach-3d-films", "zach-d-films")
    source = STYLES / style / "engine"
    stick = style == "stick-figure"
    if stick:
        source /= "template"
    project = args.project
    if project.exists():
        sys.exit(f"Choose a new project directory. Already exists: {project}")
    skip = ["__pycache__", "*.pyc"]
    if stick and not args.example:
        skip.append("audio")
    shutil.copytree(source, project, ignore=shutil.ignore_patterns(*skip))
    shutil.copyfile(ROOT / "LICENSE", project / "LICENSE")
    (project / "audio").mkdir(exist_ok=True)
    if stick and args.example:
        shutil.copyfile(project / "audio/vo_kokoro.wav", project / "audio/vo.wav")
        shutil.copyfile(project / "audio/words_ref.json", project / "audio/words_new.json")
    else:
        write(project / "script.json", [])
        if stick:
            write(project / "captions.json", {})
            (project / "web/words.js").write_text("const WORDS = [];\n", encoding="utf-8")
    print(project)


def voice_python():
    if not VPY.exists() or not (KIT / "models/voices-v1.0.bin").is_file() or not any(
            (KIT / "models").glob("sherpa-onnx-nemo-parakeet*/tokens.txt")):
        sys.exit(f'For English voice models run python "{ROOT / "scripts/setup.py"}" --voice')
    return VPY


def mix_python():
    if VPY.is_file():
        return VPY
    if all(importlib.util.find_spec(p) for p in ("scipy", "numpy")):
        return sys.executable
    sys.exit(f'For music and effects run python "{ROOT / "scripts/setup.py"}" --mix')


def voice(args, stick):
    source = args.source
    take = Path("audio/vo.wav")
    if source in ("kokoro", "elevenlabs") or not (args.timings or args.no_align):
        lines = read("script.json")
        if not isinstance(lines, list) or not lines or not all(isinstance(s, str) and s.strip() for s in lines):
            sys.exit("Fill script.json with a JSON array of non-empty sentences.")
        if any("\u0400" <= c <= "\u04ff" for c in " ".join(lines)):
            if source == "kokoro" or (args.timings is None and not args.no_align):
                sys.exit("Use a Russian recording with --timings or --no-align. The local models are English.")
    if not args.no_align and not args.timings:
        voice_python()  # Avoid incurring a TTS charge when the aligner isn't installed.
    if source == "kokoro":
        run(voice_python(), TOOLS / "tts_kokoro.py", args.speaker, args.speed)
        source = "audio/vo_kokoro.wav"
    elif source == "elevenlabs":
        source = "audio/vo_el.mp3"
        run(sys.executable, TOOLS / "tts_elevenlabs.py", source)
    if source or args.trim:
        with tempfile.TemporaryDirectory(dir="audio") as tmp:
            normalized = Path(tmp) / "vo.wav"
            filters = []
            if args.trim:
                filt = "silenceremove=start_periods=1:start_threshold=-45dB,areverse"
                filters = ["-af", f"{filt},{filt}"]
            run("ffmpeg", "-v", "error", "-i", source or take, *filters, "-ac", "1", "-ar", "44100", normalized)
            if normalized.stat().st_size < 100:
                sys.exit("The source yielded no audible samples.")
            normalized.replace(take)
    if not take.is_file():
        sys.exit("Supply a recording or a voice source.")
    if args.no_align:
        print(take.resolve())
        return
    if args.timings:
        words = read(args.timings)
        if not isinstance(words, list) or not words:
            sys.exit("Expected a non-empty array of {w,s,e} timings.")
        prev = -1
        for w in words:
            if not (isinstance(w, dict) and isinstance(w.get("w"), str) and w["w"].strip()
                    and all(isinstance(w.get(k), (int, float)) and math.isfinite(w[k]) for k in ("s", "e"))
                    and 0 <= w["s"] < w["e"] and w["s"] >= prev):
                sys.exit(f"Invalid or unordered word timing: {w}")
            prev = w["s"]
        write("audio/vo.words.json", words)
    else:
        if stick and Path("captions.json").exists():
            for old, new in read("captions.json").items():
                lines = [s.replace(old, new) for s in lines]
        write("audio/transcript.json", lines)
        run(voice_python(), KIT / "words.py", take, "audio/transcript.json")
        words = read("audio/vo.words.json")
        for idx, w in zip((i for i, line in enumerate(lines) for _ in line.split()), words):
            w["line"] = idx
        write("audio/vo.words.json", words)
    if stick:
        run(sys.executable, TOOLS / "align.py", *(["--reset-reference"] if args.reset_reference else []))
    else:
        captions = run(sys.executable, "captions.py", "audio/vo.words.json", capture_output=True)
        Path("audio/captions.js").write_bytes(captions.stdout)
        print("Apply CAPTIONS and DURATION from audio/captions.js to src/shots.js and retime the shots.")


def render_stick(target, seconds, workers):
    with tempfile.TemporaryDirectory(dir=".") as tmp:
        folder = Path(tmp)
        parts = [folder / f"part{i}.mp4" for i in range(workers)]

        def draw(i):
            run("node", TOOLS / "render.js", "video", parts[i], seconds or "", i, workers)

        with concurrent.futures.ThreadPoolExecutor(workers) as pool:
            list(pool.map(draw, range(workers)))
        if workers == 1:
            parts[0].replace(target)
            return
        playlist = folder / "list.txt"
        playlist.write_text("".join(f"file '{p.name}'\n" for p in parts if p.exists()), encoding="utf-8")
        run("ffmpeg", "-v", "error", "-f", "concat", "-i", playlist, "-c", "copy", target)


def render(args, stick):
    short = args.seconds is not None
    silent = Path("preview.silent.mp4" if short else "silent.mp4")
    final = Path(f"{args.project.name}{'.preview' if short else ''}.mp4")
    if not args.silent:
        if not Path("audio/vo.wav").is_file():
            sys.exit("Prepare the voice first or use --silent for picture only.")
        if stick and not args.voice_only:
            run(mix_python(), "audio.py")
            audio = "audio/mix.wav"
        else:
            audio = "audio/vo.wav"
    with tempfile.TemporaryDirectory(dir=".") as tmp:
        picture = Path(tmp) / "picture.mp4"
        if not args.remix:
            if stick:
                render_stick(picture, args.seconds, args.workers)
            else:
                run("node", "render.mjs", "video", picture, 30, 0, args.seconds or "")
            picture.replace(silent)
        if args.silent:
            print(silent.resolve())
            return
        out = Path(tmp) / "final.mp4"
        length = run("ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                     "stream=duration", "-of", "json", silent, capture_output=True)
        seconds = float(json.loads(length.stdout)["streams"][0].get("duration", 0))
        if not math.isfinite(seconds) or seconds <= 0:
            sys.exit("The picture has no duration.")
        video = ["-c:v", "copy"] if stick else [
            "-vf", "scale=1080:1920:flags=lanczos", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p"]
        run("ffmpeg", "-v", "error", "-i", silent, "-i", audio, "-map", "0:v", "-map", "1:a", *video,
            "-af", f"alimiter=limit=0.8:attack=2:release=60,loudnorm=I=-14:TP=-1.5:LRA=9,apad=whole_dur={seconds}",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", seconds, "-movflags", "+faststart", out)
        out.replace(final)
    print(final.resolve())


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="action", required=True)
    start = subs.add_parser("init", help="copy editable scenes into a new directory")
    start.add_argument("style", choices=("stick-figure", "zach-d-films", "zach-3d-films"))
    start.add_argument("--example", action="store_true", help="retain the stick-figure example's voice and script")
    stills = subs.add_parser("stills", help="render selected frames to project/stills")
    dubbing = subs.add_parser("voice", help="import or synthesize narration and prepare captions")
    export = subs.add_parser("render", help="encode the reel")
    for sub in (start, stills, dubbing, export):
        sub.add_argument("project", type=Path)
    stills.add_argument("times", help="comma-separated seconds")
    dubbing.add_argument("source", nargs="?", help="recording, kokoro or elevenlabs (paid). Default: audio/vo.wav")
    dubbing.add_argument("--speaker", default="am_michael", help="Kokoro voice")
    dubbing.add_argument("--speed", type=float, default=1.12)
    align = dubbing.add_mutually_exclusive_group()
    align.add_argument("--timings", type=Path, help="use an existing JSON array of {w,s,e} in seconds")
    align.add_argument("--no-align", action="store_true", help="prepare audio/vo.wav only")
    dubbing.add_argument("--reset-reference", action="store_true", help="set new baseline for stick-figure shots")
    dubbing.add_argument("--trim", action="store_true", help="trim silence before alignment")
    mode = export.add_mutually_exclusive_group()
    mode.add_argument("--silent", action="store_true", help="skip all audio steps")
    mode.add_argument("--voice-only", action="store_true", help="skip generated music and sound effects")
    export.add_argument("--remix", action="store_true", help="reuse the last silent render")
    export.add_argument("--seconds", type=float, help="short test from the start")
    export.add_argument("--workers", type=int, default=2, help="parallel stick-figure workers")
    args = parser.parse_args()
    args.project = args.project.resolve()
    if args.action == "init":
        init(args)
        return
    if args.action == "voice":
        if args.source and args.source not in ("kokoro", "elevenlabs"):
            args.source = Path(args.source).resolve(strict=True)
        if args.timings:
            args.timings = args.timings.resolve(strict=True)
            if args.trim:
                parser.error("--trim would shift the supplied timings")
    if args.action == "render":
        if args.seconds is not None and (not math.isfinite(args.seconds) or args.seconds < 1 / 30):
            parser.error("--seconds must include at least one frame")
        if args.workers < 1 or args.workers > 32:
            parser.error("--workers must be between 1 and 32")
        if args.remix and (args.silent or args.seconds):
            parser.error("--remix requires a previous full render and audio")
    if args.action == "stills":
        if any(not math.isfinite(float(t)) or float(t) < 0 for t in args.times.split(",")):
            parser.error("Use non-negative seconds")
    from kit.runtime import configure
    configure()
    os.environ["PYTHONUTF8"] = "1"
    os.chdir(args.project)
    stick = Path("web/shots.js").is_file()
    if not stick and not Path("src/shots.js").is_file():
        sys.exit("No explainer project here. Use init to make one.")
    if args.action == "stills":
        if stick:
            run("node", TOOLS / "render.js", "stills", args.times)
        else:
            run("node", "render.mjs", "stills", args.times, "stills")
        print((args.project / "stills").resolve())
    elif args.action == "voice":
        voice(args, stick)
    else:
        render(args, stick)


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as err:
        if err.stderr:
            print(err.stderr.decode("utf-8", errors="replace"), file=sys.stderr)
        sys.exit(f"{err.cmd[0]} exited with code {err.returncode}")
    except (OSError, ValueError) as err:
        sys.exit(str(err))
