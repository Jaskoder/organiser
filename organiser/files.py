import os
import shutil
from pathlib import Path

cwd = lambda: os.getcwd()
is_file = lambda f: os.path.isfile(f)
list_dir = lambda f_path: os.listdir(f_path)
join = os.path.join
path = lambda p: Path(p)
fullpath = lambda p:Path(p).resolve()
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
    operation_type = "success"

    if target.exists():
        operation_type = "renamed"
    while target.exists():
        target = dest_folder / f"{src_path.stem}_({counter}){src_path.suffix}"
        counter += 1

    try:
        shutil.move(str(src_path), str(target))
        # operation_type = "success"
    except Exception as e:
        operation_type = "failed"

    return operation_type, target

def restore(source, target):
    source_exist = exists(source)
    target_exist = exists(target)

    if target_exist:
        if source_exist:
            is_same_file = os.path.samefile(target, source)
            # I'll implemented this case later
            # The idea is to skip if it's the same file or to create a new unique file to host the target
            return
        path(source).parent.mkdir(parents=True, exist_ok=True)
        shutil.move(target, source)
    