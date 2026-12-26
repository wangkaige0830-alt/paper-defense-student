"""Install only the four reviewed skill files. Python 3.9+."""
import argparse
from pathlib import Path
import shutil
import tempfile

NAME = "paper-defense-student"
SOURCE = Path(__file__).resolve().parent / "skills" / NAME
FILES = ("SKILL.md", "agents/openai.yaml", "references/preparation.md",
         "references/verification.md")


def install(base):
    dest = base / NAME
    if dest.exists() or dest.is_symlink():
        raise FileExistsError(f"Already exists. Move the old copy aside first: {dest}")
    for item in FILES:
        path = SOURCE / item
        if not path.is_file() or path.resolve() != path:
            raise ValueError(f"Missing file or symbolic link: {path}")
    base.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=base) as work:
        stage = Path(work) / NAME
        for item in FILES:
            target = stage / item
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(SOURCE / item, target)
        if dest.exists() or dest.is_symlink():
            raise FileExistsError(dest)
        stage.rename(dest)
    return dest


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, help="Install only in this existing project")
    args = parser.parse_args()
    if args.project and not args.project.is_dir():
        parser.error("Project directory does not exist")
    try:
        print(install((args.project or Path.home()) / ".agents" / "skills"))
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
