import os


def move_file(command: str) -> None:
    parts = command.split()
    if len(parts) != 3 or parts[0] != "mv":
        raise ValueError("Usage: mv <source> <destination>")

    source, destination = parts[1], parts[2]

    separators = ("/", os.sep) + ((os.altsep,) if os.altsep else ())
    if destination.endswith(separators):
        destination = os.path.join(destination, os.path.basename(source))

    destination = os.path.normpath(destination)

    destination_dir = os.path.dirname(destination)
    if destination_dir:
        os.makedirs(destination_dir, exist_ok=True)

    with open(source, "rb") as src:
        data = src.read()
    with open(destination, "wb") as dst:
        dst.write(data)

    if os.path.abspath(source) != os.path.abspath(destination):
        os.remove(source)
