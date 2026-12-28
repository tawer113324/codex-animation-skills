#!/usr/bin/env python3
"""Build a short reel, validate its JSON spec, or inspect a rendered MP4."""
from pathlib import Path
import runpy
import subprocess
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
STYLES = HERE.parent / "assets/styles"
QUICK = sorted(p.parent.name for p in STYLES.glob("*/build.py"))
sys.path.insert(0, str(HERE / "kit"))
import anim


def main():
    anim.configure()
    args = sys.argv[1:]
    if not args or args[0] in ("--help", "-h", "--list"):
        print("python reel.py STYLE SPEC.json [--snap 0.4,1.8] [--check]")
        print("python reel.py sheet VIDEO.mp4 OUT.jpg [count]")
        print("python reel.py still VIDEO.mp4 SECONDS OUT.jpg")
        print("Styles:", ", ".join(QUICK))
        print("Use engine.py for stick-figure and zach-d-films (also zach-3d-films).")
        return
    command = args[0]
    if command in QUICK:
        path = STYLES / command / "build.py"
        sys.argv = [str(path), *args[1:]]
        runpy.run_path(str(path), run_name="__main__")
    elif command in ("sheet", "still") and len(args) in (3, 4):
        out = Path(args[2] if command == "sheet" else args[-1])
        if out.suffix.lower() not in (".jpg", ".jpeg", ".png"):
            sys.exit("Choose a .jpg or .png output file.")
        out.parent.mkdir(parents=True, exist_ok=True)
        if command == "sheet":
            anim.sheet(args[1], out, int(args[3]) if len(args) == 4 else 6)
        elif len(args) == 4:
            anim.still(args[1], float(args[2]), out)
        else:
            sys.exit("Usage: reel.py still VIDEO.mp4 SECONDS OUT.jpg")
        print(out.resolve())
    else:
        sys.exit("Unknown style or invalid command. Run reel.py --help.")


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as e:
        sys.exit(f"{e.cmd[0]} exited with code {e.returncode}.")
    except (OSError, ValueError, TypeError) as e:
        sys.exit(str(e))
