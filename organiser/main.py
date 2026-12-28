from mimes import resolve_mime_type, resolve_mime_type_folder
from files import cwd, extension, list_dir, is_file, join, move, path, exists
from colors import Colors
import argparse

current_file_path = path(__file__).resolve()
critical_files =  [".env", "desktop.ini"]
operation_stats = {
    "success" : 0,
    "failed"  : 0
}

def main(args):
    current_directory = args.path or cwd()
    current_directory_items = list_dir(current_directory)
    excluded_files = args.exclude

    if exists(current_directory):

        for item in current_directory_items:
            if item in excluded_files or item in critical_files: 
                if args.dry_run:
                    print(f"Skiping file {item} since it is excluded")
                continue #Skip exlcuded and critical files and go to the next item
        
            if is_file(item):
                    
                item_extension = extension(item).lower()
                item_mime_type = resolve_mime_type(item)
                item_mime_type_folder = resolve_mime_type_folder(item_mime_type)
                item_full_folder_path = join(item_mime_type_folder, item_extension)
    
                try:
                    if path(item).resolve() != current_file_path: #Avoid moving this script file if executed in the same directory
                        if args.dry_run:
                            print("Moving...")
                            print(f"{item}  -->  {item_full_folder_path}")

                        move(item, item_full_folder_path)
                        operation_stats["success"] += 1
                except Exception as e:
                    print(f"{e}")
                    operation_stats["failed"] += 1

    else:
        print(f"The specified directory {current_directory} doesn't exist")


if __name__ == "__main__":

    parser = argparse.ArgumentParser()
    scripts_args = ["-path","-exclude","-help", "-dry-run"]

    def print_stats():
        print(f"{Colors.Green} {operation_stats['success']} Files moved successfully")
        print(f"{Colors.Red} {operation_stats['failed']} Files failed {Colors.Reset}")

    def init_args():

        def valid_dry_run_value(value):
            truthy_values = ["y", "1", "true"]
            falsy_values = ["n", "false", "0"]
            print(value in truthy_values)

            if value not in truthy_values + falsy_values:
                raise Exception(f"Argument '-dry-run' can only accept one of [{",".join(truthy_values)}] or [{",".join(falsy_values)}]")

            return True if value in truthy_values else False
            
        for arg in scripts_args:
            if arg == "-exclude":
                parser.add_argument(arg, default=[], type=lambda arg_str: arg_str.split(","))
                continue
            if arg == "-dry-run":
                parser.add_argument(arg, default='0', type=valid_dry_run_value)
                continue
            parser.add_argument(arg)
            
            
    init_args()
    args = parser.parse_args()
    main(args)
    print_stats()