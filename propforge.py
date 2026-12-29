"""Launch PropForge operations in Blender without modifying source files."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parent
SKILL = ROOT if (ROOT / "SKILL.md").is_file() else ROOT / "propforge-review"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="action", required=True)
    for name in ("materials", "demo"):
        subs.add_parser(name).add_argument("--output", required=True, type=Path)
    audit = subs.add_parser("audit")
    audit.add_argument("source", type=Path)
    audit.add_argument("--config", required=True, type=Path)
    audit.add_argument("--report", required=True, type=Path)
    render = subs.add_parser("render")
    render.add_argument("source", type=Path)
    render.add_argument("--camera", default="Camera")
    render.add_argument("--frame", default=1, type=int)
    render.add_argument("--output", required=True, type=Path)
    export = subs.add_parser("export")
    export.add_argument("source", type=Path)
    export.add_argument("--objects", required=True)
    export.add_argument("--output", required=True, type=Path)
    options = vars(parser.parse_args())
    blender = os.getenv("BLENDER_PATH") or shutil.which("blender")
    if not blender:
        default = Path("C:/Program Files/Blender Foundation/Blender 5.3/blender.exe")
        blender = str(default) if default.is_file() else None
    if not blender:
        parser.error("Set BLENDER_PATH to the Blender executable.")
    action = options.pop("action")
    source = options.pop("source", None)
    if source and not source.is_file():
        parser.error(f"Source file does not exist: {source}")
    destination = options.get("report") or options.get("output")
    suffix = {"audit":".json","render":".png","materials":".blend","export":".fbx"}.get(action)
    if suffix and destination.suffix.lower() != suffix:
        parser.error(f"Expected a {suffix} destination.")
    if source and source.resolve() == destination.resolve():
        parser.error("Output must be separate from the source.")
    args = ["--background", "--factory-startup", "--disable-autoexec", "--threads", "6"]
    if source:
        args.append(str(source.resolve()))
    args += ["--python-exit-code", "1", "--python",
             str(SKILL / "scripts" / "blender_runner.py"), "--", action]
    for key, value in options.items():
        args += [str(value.resolve()) if isinstance(value, Path) else str(value)]
    return subprocess.run([blender, *args], check=False).returncode

if __name__ == "__main__":
    raise SystemExit(main())
