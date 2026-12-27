import mimetypes

common_mime_types_prefixes = ["image", "audio", "text", "video"]
common_mime_types_folders = {
    "image" : "Images",
    "audio" : "Audio",
    "video" : "Videos",
    "text"  : "Documents",
    "other" : "Documents"
}

def resolve_mime_type(item):
    mime, _ = mimetypes.guess_type(item)
    resolved = mime.split('/')[0] if mime else "unknown"

    if not resolved in common_mime_types_prefixes:
        resolved = "other"

    return resolved

def resolve_mime_type_folder(mime_type):
    return common_mime_types_folders[mime_type]