import os


def move_file(command: str) -> None:
    parts = command.split()
    if len(parts) != 3 or parts[0] != "mv":
        return
    source, destination = parts[1], parts[2]
    if not os.path.isfile(source):
        return
    if destination.endswith("/") or os.path.isdir(destination):
        destination = os.path.join(
            destination, os.path.basename(source)
        )
    if os.path.abspath(source) == os.path.abspath(destination):
        return
    directory = os.path.dirname(destination)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(source, "rb") as source_file:
        content = source_file.read()
    with open(destination, "wb") as destination_file:
        destination_file.write(content)
    os.remove(source)
