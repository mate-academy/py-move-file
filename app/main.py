import os


def move_file(command: str) -> None:
    command_name, source, destination = command.split()

    if not command_name == "mv" and source == destination:
        return

    if destination.endswith("/"):
        directory = destination.rstrip("/")
        parts = directory.split("/")

        current_path = ""
        for part in parts:
            current_path = os.path.join(current_path, part)
            if not os.path.exists(current_path):
                os.mkdir(current_path)

        destination = os.path.join(directory, os.path.basename(source))
    else:
        directory = os.path.dirname(destination)

        if directory:
            current_path = ""
            for part in directory.split("/"):
                current_path = os.path.join(current_path, part)
                if not os.path.exists(current_path):
                    os.mkdir(current_path)

    with open(source, "r") as file_from:
        content = file_from.read()

    with open(destination, "w") as file_to:
        file_to.write(content)

    os.remove(source)
