import os


def move_file(command: str) -> None:
    parts = command.split()

    if len(parts) != 3 or parts[0] != "mv":
        return

    _, source_file_name, destination_path = parts

    if destination_path.endswith("/"):
        destination_path = os.path.join(
            destination_path,
            os.path.basename(source_file_name)
        )

    destination_directory = os.path.dirname(destination_path)

    if destination_directory:
        os.makedirs(destination_directory, exist_ok=True)

    if not os.path.isfile(source_file_name):
        return

    with open(source_file_name, "r") as source_file:
        content = source_file.read()

    with open(destination_path, "w") as destination_file:
        destination_file.write(content)

    os.remove(source_file_name)


if __name__ == "__main__":
    pass
