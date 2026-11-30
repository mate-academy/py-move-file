import os


def move_file(command: str) -> None:
    parts = command.split()

    if len(parts) != 3 or parts[0] != "mv":
        return

    _, source, destination = parts

    if source == destination:
        return

    # If destination ends with "/", it's a directory — join source file name
    if destination.endswith("/"):
        destination = os.path.join(destination, os.path.basename(source))

    # Create all intermediate directories for the destination path
    destination_dir = os.path.dirname(destination)
    if destination_dir:
        os.makedirs(destination_dir, exist_ok=True)

    # Read source content, write to destination, remove source
    with open(source, "rb") as file_in:
        content = file_in.read()

    with open(destination, "wb") as file_out:
        file_out.write(content)

    os.remove(source)
