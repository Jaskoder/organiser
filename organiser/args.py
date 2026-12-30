import argparse

parser = argparse.ArgumentParser()

NO_VALUE = object()

class Argument:
    def __init__(self, name, default_value = ""):
        self.name = name
        self.default_value = default_value

defaults_arguments = [
    Argument("-exclude", []),
    Argument("--verbose", False),
    Argument("-undo", ''),
    Argument("-history-id", None)
]

def init_args():
    for arg in defaults_arguments:
        name = arg.name
        default_value = arg.default_value

        match(name):
            case "-exclude":
                parser.add_argument(name, default=default_value, type=lambda arg:arg.split(','))
            case "--verbose":
                parser.add_argument(name, default=default_value, action='store_true')
            case "-undo":
                parser.add_argument(name, action='store_true')
            case "-history-id":
                parser.add_argument(name, default="last")
            case _:
                parser.add_argument(name, default=default_value)


def require_arg(name, args, default=None):
    value = getattr(args, name, default)
    if value is None:
        raise Exception(f"{name} required")

init_args()