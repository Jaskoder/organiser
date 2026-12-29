from mimes import resolve_mime_type, resolve_mime_type_folder
from files import cwd, extension, list_dir, is_file, join, move, path, exists
from history import history_manager
from colors import Colors
from utils import generate_uuid4

import argparse

current_file_path = path(__file__).resolve()
critical_files =  [".env", "desktop.ini"]
operation_stats = {
    "success" : 0,
    "failed"  : 0,
    "renamed" : 0,
    "skipped" : 0
}

def main(args):
    current_directory = cwd()
    current_directory_items = list_dir(current_directory)
    excluded_files = args.exclude
    current_history_id = generate_uuid4()
            
    for item in current_directory_items:
        
        if item in excluded_files or item in critical_files: 
            operation_stats["skipped"] += 1
            if args.verbose:
                print(f"Skiping item {item} as it is excluded or it is a critical file")
            continue #Skip exlcuded and critical files and go to the next item
        
        if is_file(item):
                    
            item_extension = extension(item).lower()
            item_mime_type = resolve_mime_type(item)
            item_mime_type_folder = resolve_mime_type_folder(item_mime_type)
            item_full_folder_path = join(item_mime_type_folder, item_extension)
    
            try:
                if path(item).resolve() != current_file_path: #Avoid moving this script file if executed in the same directory
                    operation_result, target = move(item, item_full_folder_path)
                    operation_stats[operation_result] += 1

                    if args.verbose:
                        print(f"{operation_result} : {item} to {target}")

                    history_manager.history.get_history(current_history_id).append({
                        "type" : operation_result, 
                        "source" : item, 
                        "target" : str(target)
                    })

                    history_manager.commit()
            
            except Exception as e:
                print(f"{e}")
                operation_stats["failed"] += 1


if __name__ == "__main__":

    parser = argparse.ArgumentParser()
    scripts_args = ["-exclude","-help", "--verbose"]

    def print_stats():
        print(f"{Colors.Green} {operation_stats['success']} Files moved successfully")
        print(f"{Colors.Red} {operation_stats['failed']} Files failed {Colors.Reset}")
        print(f"{Colors.Blue} {operation_stats['renamed']} Files renamed {Colors.Reset}")
        print(f" {operation_stats['skipped']} Files skipped")

    def init_args():
            
        for arg in scripts_args:
            if arg == "-exclude":
                parser.add_argument(arg, default=[], type=lambda arg_str: arg_str.split(","))
                continue
            if arg == "--verbose":
                parser.add_argument(arg, default=False, action='store_true')
                continue
            parser.add_argument(arg)
            
            
    init_args()
    args = parser.parse_args()
    print(history_manager.name)
    main(args)
    print_stats()