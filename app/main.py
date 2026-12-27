import os


def move_file(command: str) -> None:
    parts = command.split()
    if len(parts) != 3 or parts[0] != "mv":
        raise ValueError(
            "Invalid command. Expected format: mv <source> <target>"
        )
    _, source, target = parts

    if target.endswith(("/", "\\")) or os.path.isdir(target):
        directory = target.rstrip("\\")
        filename = os.path.basename(source)
        target = os.path.join(directory, filename)

    directory = os.path.dirname(target)

    if directory:
        current_path = ""

        normalized_directory = os.path.normpath(directory)

        for folder in normalized_directory.split(os.sep):
            current_path = os.path.join(current_path, folder)

            if not os.path.exists(current_path):
                os.mkdir(current_path)

    with open(source, "r") as file:
        content = file.read()

    with open(target, "w") as file:
        file.write(content)

    os.remove(source)
