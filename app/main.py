import os


def move_file(command: str) -> None:
    data = command.split(" ")
    source = data[1]
    destination = data[2]

    if destination[-1] == "/":
        os.makedirs(destination, exist_ok=True)
        destination = os.path.join(destination, os.path.basename(source))

    dest_dir = os.path.dirname(destination)
    if dest_dir:
        os.makedirs(dest_dir, exist_ok=True)

    os.rename(source, destination)
