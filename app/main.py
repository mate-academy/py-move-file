import os


def move_file(command: str) -> None:
    args = command.split()
    if len(args) != 3:
        return
    cmd, from_file, to_file = args
    if cmd != "mv" or from_file == to_file or not os.path.exists(from_file):
        return
    if to_file.endswith("/"):
        to_file = os.path.join(to_file, os.path.basename(from_file))
    _create_path(to_file)
    with open(from_file, "r") as source, open(to_file, "w") as target:
        target.write(source.read())
    os.remove(from_file)


def _create_path(path: str) -> None:
    normalized = os.path.normpath(path)
    drive, tail = os.path.splitdrive(normalized)
    parts = tail.split(os.sep)
    current_path = drive + os.sep if os.path.isabs(normalized) else drive
    for index, part in enumerate(parts):
        if part == "" or index == len(parts) - 1:
            continue
        current_path = os.path.join(current_path, part)
        if not os.path.exists(current_path):
            os.mkdir(current_path)
