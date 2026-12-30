import uuid
from organiser.colors import Colors

generate_uuid4 = lambda:str(uuid.uuid4())

operation_stats = {
    "success" : 0,
    "failed"  : 0,
    "renamed" : 0,
    "skipped" : 0
}

def print_stats(operation_stats):
    print(f"{Colors.Green} {operation_stats['success']} Files moved successfully")
    print(f"{Colors.Red} {operation_stats['failed']} Files failed {Colors.Reset}")
    print(f"{Colors.Blue} {operation_stats['renamed']} Files renamed {Colors.Reset}")
    print(f" {operation_stats['skipped']} Files skipped")