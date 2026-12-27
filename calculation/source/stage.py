"""Populate missing inputs beside the standalone source folder. Preserve user edits."""
from pathlib import Path
from shutil import copyfile
here=Path(__file__).resolve().parent
root=here.parent
for path in (here/'inputs').rglob('*'):
    if not path.is_file():continue
    dst=root/path.relative_to(here/'inputs')
    if not dst.exists():
        dst.parent.mkdir(parents=True,exist_ok=True)
        copyfile(path,dst)
(root/'air').mkdir(exist_ok=True)
