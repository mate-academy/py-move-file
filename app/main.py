import os


def move_file(command: str) -> None:
    parts = command.split()
    if len(parts) != 3 or parts[0] != "mv":
        return

    _, source, destination = parts

    if source == destination:
        return

    if destination.endswith("/"):
        destination = os.path.join(destination, os.path.basename(source))

    dest_dir = os.path.dirname(destination)
    if dest_dir:
        os.makedirs(dest_dir, exist_ok=True)

    with open(source, "r", encoding="utf-8") as src_file, open(
        destination, "w", encoding="utf-8"
    ) as dst_file:
        dst_file.write(src_file.read())

    os.remove(source)
