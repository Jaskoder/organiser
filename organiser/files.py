import os
import shutil
from pathlib import Path

cwd = lambda: os.getcwd()
is_file = lambda f: os.path.isfile(f)
list_dir = lambda f_path: os.listdir(f_path)
join = os.path.join


def make_dir_if_not_exists(dir):
    if not os.path.exists(dir):
        os.makedirs(dir)

def extension(item):
    return Path(item).suffix[1:]

def move(src, dest):
    shutil.move(src, dest)