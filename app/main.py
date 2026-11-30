import os


def move_file(command: str) -> None:
    parts = command.split()

    if len(parts) != 3 or parts[0] != "mv":
        return

    _, source, destination = parts

    if source == destination:
        return

    if destination.endswith("/"):
        destination = destination + os.path.basename(source)

    destination_dir = os.path.dirname(destination)
    if destination_dir:
        os.makedirs(destination_dir, exist_ok=True)

    with open(source, "rb") as file_in:
        content = file_in.read()

    with open(destination, "wb") as file_out:
        file_out.write(content)

    os.remove(source)
