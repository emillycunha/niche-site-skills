"""Build the user download from the same folders the skills CLI installs."""
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile

root = Path(__file__).resolve().parents[1] / "skills"
folders = sorted(root.iterdir())
if not folders or not (root / "niche-site-coach").is_dir():
    raise ValueError("Missing coach")

allowed = {"SKILL.md", "Master-Prompt.txt", "START-HERE.txt", "Example.txt",
           "Audit-Record.txt", "90-Day-Tracker.xlsx", "The-Operating-Loop.png"}
files = []
for folder in folders:
    if folder.is_symlink() or not folder.is_dir() or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", folder.name):
        raise ValueError(f"Unexpected directory: {folder.name}")
    paths = sorted(folder.iterdir())
    for p in paths:
        if p.is_symlink() or not p.is_file() or p.name not in allowed or not p.stat().st_size:
            raise ValueError(f"Check the contents of {folder.name}/{p.name}")
    for required in ("SKILL.md", "Master-Prompt.txt"):
        if folder / required not in paths:
            raise ValueError(f"Missing {folder.name}/{required}")
    header = (folder / "SKILL.md").read_text(encoding="utf-8").split("---", 2)
    if (len(header) != 3 or header[0] or not header[2].strip()
            or f"name: {folder.name}" not in header[1].splitlines()
            or not re.search(r"(?m)^description: \S", header[1])):
        raise ValueError(f"Invalid skill metadata: {folder.name}")
    files.extend(paths)

with ZipFile("emilly-skills.zip", "w", compression=ZIP_DEFLATED) as archive:
    for path in files:
        archive.write(path, path.relative_to(root).as_posix())
print(f"{len(folders)} skills, {len(files)} files")
