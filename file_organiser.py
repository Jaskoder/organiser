from pathlib import Path

import os
import shutil
import mimetypes

common_mime_types_prefixes = ["image", "audio", "text", "video"]
common_mime_types_folders = {
    "image" : "Images",
    "audio" : "Audio",
    "video" : "Videos",
    "text"  : "Documents",
    "other" : "Documents"
}

def resolve_mime_type(item_path):
    mime_type, _ = mimetypes.guess_type(item_path)
    resolved = mimetypes

    if not mime_type or mime_type not in common_mime_types_prefixes:
        resolved = "other"
    return resolved


def resolve_mime_type_folder(mime_type):
    return common_mime_types_folders[mime_type]


def main():
    current_directory = os.getcwd()
    current_items = os.listdir(current_directory)

    for item in current_items:
        if os.path.isfile(item):
            # mime_type = get_shortened_mime_type()
            pass

if __name__ == "__main__":
    main()