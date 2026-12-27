from mimes import resolve_mime_type, resolve_mime_type_folder
from files import cwd,make_dir_if_not_exists, extension, list_dir, is_file, join, move

def main():
    current_directory = cwd()
    current_directory_items = list_dir(current_directory)

    for item in current_directory_items:
        
        if is_file(item):
            
            item_extension = extension(item)
            item_mime_type = resolve_mime_type(item)
            item_mime_type_folder = resolve_mime_type_folder(item_mime_type)
            item_full_folder_path = join(item_mime_type_folder, item_extension)

            make_dir_if_not_exists(item_full_folder_path)
            move(item, item_full_folder_path)

if __name__ == "__main__":
    main()