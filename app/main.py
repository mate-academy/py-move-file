import os


def move_file(command: str) -> None:
    parts = command.split()
    if len(parts) != 3 or parts[0] != "mv":
        return
    _, source, destination = parts
    if not os.path.exists(source):
        return
    if destination.endswith("/"):
        full_path = os.path.join(destination, os.path.basename(source))
    else:
        full_path = destination
    if full_path == source:
        return
    directory = os.path.dirname(full_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(source, "r") as file_in, open(full_path, "w") as file_out:
        file_out.write(file_in.read())
    os.remove(source)
