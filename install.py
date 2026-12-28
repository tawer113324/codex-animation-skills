"""Copy Animation Reels into a Codex skills directory without replacing existing files."""
import argparse
import os
from pathlib import Path
import shutil
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser()
    parser.add_argument("--skills-dir", type=Path, default=home / "skills",
                        help="Parent directory for animation-reels")
    args = parser.parse_args()
    src = Path(__file__).resolve().parent / "skills" / "animation-reels"
    target = (args.skills_dir.expanduser() / src.name).resolve()
    if not (src / "SKILL.md").is_file():
        sys.exit("Missing skills/animation-reels/SKILL.md. Extract the complete repository first.")
    if target.exists() or src in target.parents:
        sys.exit(f"Destination already exists or is within the source directory: {target}\n"
                 "Choose a new --skills-dir to preserve your existing files.")
    excludes = shutil.ignore_patterns("node_modules", ".venv", "__pycache__", "bin",
                                      "models", "*.pyc", ".DS_Store", "Thumbs.db", ".env*")
    shutil.copytree(src, target, ignore=excludes)
    print(f"Installed $animation-reels in {target}")
    print(f'Run "{sys.executable}" "{target / "scripts" / "setup.py"}" to prepare the renderer.')


if __name__ == "__main__":
    main()
