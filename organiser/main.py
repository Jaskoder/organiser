from mimes import resolve_mime_type, resolve_mime_type_folder
from files import cwd, extension, list_dir, is_file, join, move, path
import argparse

current_file_path = path(__file__).resolve()
critical_files =  [".env", "desktop.ini"]

def main(args):
    current_directory = cwd()
    current_directory_items = list_dir(current_directory)
    excluded_files = args.exclude

    for item in current_directory_items:
        if item in excluded_files or item in critical_files: 
            continue #Skip exlcuded and critical files and go to the next item

        if is_file(item):
            
            item_extension = extension(item).lower()
            item_mime_type = resolve_mime_type(item)
            item_mime_type_folder = resolve_mime_type_folder(item_mime_type)
            item_full_folder_path = join(item_mime_type_folder, item_extension)

            try:
                if path(item).resolve() != current_file_path: #Avoid moving this script file if executed in the same directory
                    move(item, item_full_folder_path)
            except Exception as e:
                print(f"{e}")


if __name__ == "__main__":
    
    parser = argparse.ArgumentParser()
    scripts_args = ["-exclude","-help"]

    def init_args():
        for arg in scripts_args:
            if arg == "-exclude":
                parser.add_argument(arg, default=[], type=lambda arg_str: arg_str.split(","))
                continue
            parser.add_argument(arg)
            
            
    init_args()
    args = parser.parse_args()
    main(args)