#!/usr/bin/env python3
"""Render either five-second character example into a fresh local project."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path.cwd()
ENGINE = ROOT / "skills" / "animation-reels" / "scripts" / "engine.py"


def replace(path, old, new, count=1):
    source = path.read_text(encoding="utf-8")
    if source.count(old) != count:
        raise SystemExit(f"Unexpected template in {path}. Check the engine version.")
    path.write_text(source.replace(old, new), encoding="utf-8")


def full_hd(project):
    # Draw the WebGL framebuffer and postprocessing targets at the output resolution.
    replace(project / "src/main.js", "const W = 720, H = 1280;", "const W = 1080, H = 1920;")
    replace(project / "render.mjs", "width: 720, height: 1280", "width: 1080, height: 1920", 2)
    replace(project / "index.html", "width: 720px; height: 1280px;", "width: 1080px; height: 1920px;")
    replace(project / "index.html", "left: 730px;", "left: 1090px;")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("style", choices=("stick-figure", "zach-d-films"))
    args = parser.parse_args()
    source = ROOT / "examples" / args.style / "shots.js"
    if not ENGINE.is_file() or not source.is_file():
        parser.error("Run from the root of the codex-animation-skills checkout.")

    project = ROOT / "work" / args.style
    version = 1
    while project.exists() or project.is_symlink():
        version += 1
        project = project.with_name(f"{args.style}-{version}")

    subprocess.run([sys.executable, ENGINE, "init", args.style, project], check=True)
    if args.style == "zach-d-films":
        full_hd(project)
        folder = "src"
    else:
        folder = "web"  # The 2D engine already uses a 1080 x 1920 canvas.
    shutil.copyfile(source, project / folder / "shots.js")
    subprocess.run([sys.executable, ENGINE, "render", project, "--silent"], check=True)


if __name__ == "__main__":
    main()
