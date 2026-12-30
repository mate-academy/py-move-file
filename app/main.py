import os


def move_file(command: str) -> None:
    cmd, source, dest = command.split()
    if cmd != "mv":
        return

    if dest.endswith("/"):
        dest = os.path.join(dest, os.path.basename(source))

    with open(source, "rb") as f:
        data = f.read()

    parent = os.path.dirname(dest)
    if parent:
        os.makedirs(parent, exist_ok=True)

    with open(dest, "wb") as f:
        f.write(data)

    os.remove(source)
