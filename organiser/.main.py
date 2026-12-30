from mimes import resolve_mime_type, resolve_mime_type_folder
from files import cwd, extension, list_dir, is_file, join, move, path, fullpath
from history import history_manager
from colors import Colors
from utils import generate_uuid4, print_stats
from args import parser, require_arg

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

    if args.undo:
        history_id = args.history_id
        requested_history = history_manager.history.get_history(
            history_manager.last_id if history_id == "last" else history_id, update_current=False, default=None
        )

        if not requested_history:
            raise Exception(f"Could not resolve history with id {history_id}")

        print(requested_history)
        return

            
            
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
                        "source" : str(fullpath(item)), 
                        "target" : str(target.resolve())
                    })

                    history_manager.commit()
            
            except Exception as e:
                print(f"{e}")
                operation_stats["failed"] += 1


if __name__ == "__main__":

    args = parser.parse_args()

    if args.undo:
        require_arg("history_id", args)
    
    print(history_manager.name)
    main(args)
    print_stats(operation_stats)