"""Install the packaged skill within a project folder."""
import argparse
from pathlib import Path
import shutil

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", choices=("codex","claude"))
    parser.add_argument("--project",type=Path,default=Path.cwd())
    options=parser.parse_args()
    root=Path(__file__).resolve().parent
    dest=options.project.resolve()/(".agents" if options.host=="codex" else ".claude")/"skills"/"propforge-review"
    if dest.exists():
        parser.error(f"Already installed at {dest}")
    shutil.copytree(root/"propforge-review",dest,ignore=shutil.ignore_patterns("__pycache__","*.blend1"))
    shutil.copy2(root/"propforge.py",dest/"propforge.py")
    # The launcher looks either beside itself in the installed skill or under the repo root.
    print(f"Installed {options.host} skill at {dest}")
if __name__=="__main__":
    main()
