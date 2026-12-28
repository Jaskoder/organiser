import os
import shutil
from pathlib import Path

cwd = lambda: os.getcwd()
is_file = lambda f: os.path.isfile(f)
list_dir = lambda f_path: os.listdir(f_path)
join = os.path.join
path = lambda p: Path(p)
exists = os.path.exists


def make_dir_if_not_exists(dir):
    if not os.path.exists(dir):
        os.makedirs(dir)

def extension(item):
    return Path(item).suffix[1:]

def move(src : str | Path, dest : str | Path):
    src_path = Path(src)
    dest_folder = Path(dest)
    dest_folder.mkdir(parents=True, exist_ok=True)
    target = dest_folder / src_path.name
    counter = 1

    while target.exists():
        target = dest_folder / f"{src_path.stem}_({counter}){src_path.suffix}"
        counter += 1

    shutil.move(str(src_path), str(target))