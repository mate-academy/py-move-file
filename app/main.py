import os


def move_file(command: str) -> None:
    parts = command.split(" ")
    if len(parts) != 3 or parts[0] != "mv":
        raise ValueError
    _, source_path, destination_path = parts
    if destination_path.endswith("/"):
        target_dir_path = (
            destination_path if destination_path == "/"
            else destination_path[:-1]
        )
        target_file_path = os.path.join(
            target_dir_path, os.path.basename(source_path)
        )
    else:
        target_file_path = destination_path
    target_dir = os.path.dirname(target_file_path)
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
    with open(source_path, "r") as source_file:
        file_content = source_file.read()
    with open(target_file_path, "w") as target_file:
        target_file.write(file_content)
    os.remove(source_path)
