"""Find skill-local executables without changing system or user configuration."""
import os
import shutil
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parent
MODULES = KIT / "node_modules"
BIN = KIT / "bin"
EXE = ".exe" if os.name == "nt" else ""
VENV_PY = KIT / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def browser():
    if os.getenv("ANIM_BROWSER"):
        return os.environ["ANIM_BROWSER"]
    if os.name == "nt":
        roots = [os.getenv(key) for key in ("ProgramFiles", "ProgramFiles(x86)", "LOCALAPPDATA")]
        for channel, relative in [("chrome", "Google/Chrome/Application/chrome.exe"),
                                  ("msedge", "Microsoft/Edge/Application/msedge.exe")]:
            if any(root and (Path(root) / relative).is_file() for root in roots):
                return channel
    if sys.platform == "darwin" and Path("/Applications/Google Chrome.app").is_dir():
        return "chrome"
    if sys.platform.startswith("linux") and Path("/opt/google/chrome/chrome").is_file():
        return "chrome"
    return "bundled"


def configure():
    """Only alter the calling process and its descendants."""
    os.environ["PYTHONUTF8"] = "1"
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    os.environ["ANIM_BROWSER"] = browser()
    os.environ["NODE_PATH"] = str(MODULES)
    paths = [str(BIN)]
    if not shutil.which("ffprobe"):
        for probe in (MODULES / "@ffprobe-installer").glob("*/ffprobe" + EXE):
            if probe.is_file():
                paths.append(str(probe.parent))
                break
    os.environ["PATH"] = os.pathsep.join(paths + [os.environ.get("PATH", "")])
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")


def missing():
    fail = [tool for tool in ("node", "ffmpeg", "ffprobe") if not shutil.which(tool)]
    for name in ("playwright", "three", "gsap", "@fontsource/inter", "@fontsource/montserrat"):
        if not (MODULES / name / "package.json").is_file():
            fail.append(name)
    return fail
