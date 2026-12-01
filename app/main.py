import os


def move_file(command: str) -> None:
    parts = command.split()
    if len(parts) != 3 or parts[0] != "mv":
        raise ValueError("Usage: mv <source> <destination>")

    source, destination = parts[1], parts[2]

    # A trailing "/" means the destination is a directory,
    # so keep the original file name inside it.
    if destination.endswith("/"):
        destination += os.path.basename(source)

    # Create each directory level only if it doesn't exist yet.
    *directories, _ = destination.split("/")
    current = ""
    for part in directories:
        if not part:
            continue
        current = os.path.join(current, part) if current else part
        if not os.path.isdir(current):
            os.mkdir(current)

    # Copy the contents to the destination.
    with open(source, "rb") as src:
        data = src.read()
    with open(destination, "wb") as dst:
        dst.write(data)

    # Remove the source (unless source and destination are the same file).
    if os.path.abspath(source) != os.path.abspath(destination):
        os.remove(source)
