from args import parser, require_arg
from mimes import resolve_mime_type, resolve_mime_type_folder
from files import move, make_dir_if_not_exists, extension, path, fullpath, list_dir, is_file, cwd, join
from history import history_manager
from colors import Colors
from utils import print_stats, generate_uuid4, operation_stats

def main(args):
    
    critical_system_files = [".env", "desktop.ini"]
    current_file_path = path(__file__).resolve()
    exculded_items = args.exclude
    current_directory = cwd()

    def should_skip(item : str):
        is_hidden = item.startswith(".")
        is_critical_system_file = item in critical_system_files
        is_current_file = path(item).resolve() == current_file_path
        is_excluded = item in exculded_items

        return any([
            is_hidden,
            is_critical_system_file,
            is_current_file,
            is_excluded
        ])

    def handle_undo():
        undo_history_id = args.history_id
        requested_history = history_manager.history.get_history(
            history_id=history_manager.last_id if undo_history_id == "last" else undo_history_id,
            update_current=False,
            default=None
        )

        if not requested_history:
            raise Exception(f"Could not resolve history with id {undo_history_id}")

        for history_record in requested_history:
            operation_type = history_record["type"]
            record_source = history_record["source"]
            record_target = history_record["target"]

            try:
                pass
            except:
                pass

    def handle_move():
        current_directory_items = list_dir(current_directory)
        current_history_id = generate_uuid4()

        for directory_item in current_directory_items:
            if is_file(directory_item):

                should_skip_item = should_skip(directory_item)
                item_extension = extension(directory_item)
                item_mime_type = resolve_mime_type(directory_item)
                item_mime_type_folder = resolve_mime_type_folder(item_mime_type)
                item_full_folder_path = join(item_mime_type_folder, item_extension)

                if should_skip_item:
                    if args.verbose:
                        print(f"Skipped item {directory_item}")
                    continue

                try:
                    operation_result, target = move(directory_item, item_full_folder_path)
                    operation_stats[operation_result] += 1

                    history_manager.history.get_history(current_history_id, default=[]).append({
                        "type" : operation_result,
                        "source" : str(fullpath(directory_item)),
                        "target" : str(fullpath(target))
                    })

                    history_manager.commit()

                    if args.verbose:
                        print(f"{operation_result} : {directory_item} to {target}")
                except Exception as e:
                    operation_stats["failed"] += 1
                    print(f"{e}")
    if args.undo:
        handle_undo()
    else:
        handle_move()

    if __name__ == "__main__":
        args = parser.parse_args()
        main(args)
        print_stats(operation_stats)