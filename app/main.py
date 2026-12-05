import os


def move_file(command: str) -> None:
    args = command.split()
    if len(args) != 3:
        return
    cmd, from_file, to_file = args
    if cmd != "mv" or from_file == to_file or not os.path.exists(from_file):
        return
    _create_path(to_file)
    with open(from_file, "r") as source, open(to_file, "w") as target:
        target.write(source.read())
    os.remove(from_file)


def _create_path(path: str) -> None:
    args = path.split("/")
    current_path = ""
    for arg in args:
        if arg == args[-1]:
            break
        current_path = os.path.join(current_path, arg)
        if not os.path.exists(current_path):
            os.makedirs(current_path)
