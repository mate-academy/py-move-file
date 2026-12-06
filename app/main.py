import os


def move_file(command: str) -> None:
    parts = command.split()
    if len(parts) != 3:
        return

    file_operation, source_file, file_destination = parts

    if file_operation != "mv":
        return

    if not os.path.isfile(source_file):
        return
    if file_destination.endswith("/"):
        file_destination = os.path.join(
            file_destination,
            os.path.basename(source_file)
        )
    if os.path.abspath(source_file) == os.path.abspath(file_destination):
        return
    directory = os.path.dirname(file_destination)

    if directory:
        os.makedirs(directory, exist_ok=True)

    with (
        open(source_file, "rb") as file_object_in,
        open(file_destination, "wb") as file_object_copy
    ):
        content = file_object_in.read()
        file_object_copy.write(content)

    os.remove(source_file)
