import os


def move_file(command: str) -> None:
    parts = command.split()
    if len(parts) != 3 or parts[0] != "mv":
        return
    _, source, destination = parts
    if destination.endswith("/"):
        destination = os.path.join(
            destination,
            os.path.basename(source),
        )
    directory = os.path.dirname(destination)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(source, "rb") as source_file:
        content = source_file.read()
    with open(destination, "wb") as destination_file:
        destination_file.write(content)
    os.remove(source)
