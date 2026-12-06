import os


def move_file(command: str) -> None:
    parts = command.split()
    if len(parts) != 3 or parts[0] != "mv":
        return

    _, source, destination = parts
    if source == destination:
        return

    if destination.endswith("/"):
        directory = destination
        destination = os.path.join(directory, os.path.basename(source))
    else:
        directory = os.path.dirname(destination)

    try:
        with open(source, "rb") as file_in:
            content = file_in.read()
    except FileNotFoundError:
        return

    if directory:
        os.makedirs(directory, exist_ok=True)

    with open(destination, "wb") as file_out:
        file_out.write(content)

    os.remove(source)
