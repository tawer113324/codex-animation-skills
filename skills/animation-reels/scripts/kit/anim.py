"""Shared template preparation and FFmpeg helpers for short, seekable compositions."""
import argparse
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

from runtime import KIT, MODULES, configure, missing

FPS = 30


def run(*cmd):
    subprocess.run([str(x) for x in cmd], check=True)


def probe(video):
    raw = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                   "stream=width,height,duration,nb_frames,codec_name", "-of", "json", str(video)])
    return json.loads(raw)["streams"][0]


def sheet(video, out, n=6):
    """Sample evenly across the timeline, with the Reels safe area marked in red."""
    n = int(n)
    if not 1 <= n <= 24:
        sys.exit("Use 1 to 24 samples.")
    info = probe(video)
    # Pad the last frame for clips shorter than the requested sample count.
    rate = n / float(info["duration"])
    vf = (f"tpad=stop_mode=clone:stop_duration=0.1,fps={rate:.8f},scale=270:480,"
          f"drawbox=x=25:y=55:w=220:h=320:color=red@0.8:t=2,tile={n}x1")
    run("ffmpeg", "-nostdin", "-v", "error", "-y", "-i", video, "-vf", vf, "-frames:v", 1, "-q:v", 2, out)


def still(video, t, out):
    if not 0 <= t < float(probe(video)["duration"]):
        sys.exit("Frame time must fall inside the video.")
    run("ffmpeg", "-nostdin", "-v", "error", "-y", "-i", video, "-ss", f"{t:.5f}", "-frames:v", 1, "-q:v", 2, out)


def copy(src, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dest)


def cyrillic(html, work):
    """Pair the bundled Latin web fonts with Cyrillic subsets where needed."""
    css = []
    for family, weight in sorted(set(re.findall(r"@font-face\s*{\s*font-family:'([^']+)';font-weight:(\d+)", html))):
        font = "montserrat" if family in ("Montserrat", "Archivo Black", "Pixelify") else "inter"
        bold = "900" if family == "Archivo Black" else weight
        name = f"{font}-cyrillic-{bold}-normal.woff2"
        file = MODULES / "@fontsource" / font / "files" / name
        if file.is_file():
            copy(file, work / "fonts" / name)
            css.append("@font-face{font-family:'" + family + "';font-weight:" + weight +
                       ";src:url(fonts/" + name + ") format('woff2');unicode-range:U+0400-045F,U+0490-0491,U+04B0-04B1;}")
    return html.replace("</style>", "\n".join(css) + "\n</style>", 1)


def prepare(template, spec, length, work, three=False):
    html = template.read_text(encoding="utf-8-sig")
    if "__SPEC__" not in html:
        sys.exit("The template must include __SPEC__.")
    for f in (KIT / "fonts").glob("*.woff2"):
        copy(f, work / "fonts" / f.name)
    copy(MODULES / "gsap/dist/gsap.min.js", work / "vendor/gsap.min.js")
    if three:
        t = MODULES / "three"
        copy(t / "build/three.module.js", work / "vendor/three/three.module.js")
        for rel in ["environments/RoomEnvironment.js", "geometries/RoundedBoxGeometry.js", "utils/BufferGeometryUtils.js"]:
            copy(t / "examples/jsm" / rel, work / "vendor/three/addons" / rel)
    data = json.dumps(spec, ensure_ascii=False, allow_nan=False).replace("<", "\\u003c")
    html = cyrillic(html, work).replace("__DURATION__", f"{length:.5f}").replace("__SPEC__", data)
    (work / "index.html").write_text(html, encoding="utf-8")


def build(template, defaults, duration=lambda spec: 4.0, three=False, check=None):
    configure()
    parser = argparse.ArgumentParser(description="Build a short animation from a UTF-8 JSON object.")
    parser.add_argument("spec", type=Path)
    parser.add_argument("--snap", help="Comma-separated seconds to capture as PNG instead of rendering a movie")
    parser.add_argument("--check", action="store_true", help="Validate the spec and report the duration")
    args = parser.parse_args()
    file = args.spec.resolve(strict=True)
    values = json.loads(file.read_text(encoding="utf-8-sig"))
    if not isinstance(values, dict):
        parser.error("Expected a JSON object.")
    unknown = sorted(set(values) - set(defaults) - {"out", "template", "hold"})
    if unknown:
        print("Extra fields (only custom templates can use these): " + ", ".join(unknown))
    spec = {**defaults, **values}
    if check:
        check(spec)
    hold = float(spec.get("hold", 0))
    if not math.isfinite(hold) or hold < 0:
        parser.error("hold must be a non-negative number of seconds.")
    length = duration(spec) + hold
    if spec.get("template"):
        template = (file.parent / spec["template"]).resolve(strict=True)
    out = file.parent / spec["out"] if spec.get("out") else file.with_suffix(".mp4")
    if out.suffix.lower() != ".mp4":
        parser.error("out must be an MP4 path.")
    times = [float(t) for t in args.snap.split(",")] if args.snap is not None else []
    if not all(0 <= t <= length for t in times):
        parser.error(f"Snapshot times must be between 0 and {length:g}.")
    if args.check:
        print(f"OK | {length:g} s | 1080x1920 | {FPS} fps | {out}")
        return
    if missing():
        sys.exit(f'Missing {", ".join(missing())}. Run python "{KIT.parent / "setup.py"}".')
    out.parent.mkdir(parents=True, exist_ok=True)
    # Work in a new directory so parallel jobs never delete each other's inputs or previous exports.
    with tempfile.TemporaryDirectory(prefix="reel-", dir=out.parent) as temp:
        stage = Path(temp)
        scene = stage / "scene"
        prepare(template, spec, length, scene, three)
        target = stage / ("snaps" if times else "movie.mp4")
        run("node", KIT / "render.cjs", scene, target, length, FPS, *times)
        if times:
            dest = out.with_suffix(".snaps")
            dest.mkdir(exist_ok=True)
            for image in sorted(target.glob("*.png")):
                print(image.replace(dest / image.name))
            return
        meta = probe(target)
        if (meta["width"], meta["height"], meta["codec_name"]) != (1080, 1920, "h264") or abs(
                int(meta["nb_frames"]) - length * FPS) > .501:
            sys.exit(f"Unexpected video stream: {meta}")
        grid = stage / "sheet.jpg"
        sheet(target, grid)
        print(target.replace(out))
        print(grid.replace(out.with_suffix(".sheet.jpg")))
