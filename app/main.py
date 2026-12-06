import os


def move_file(command: str) -> None:
    command_parts = command.split()
    if len(command_parts) != 3:
        return
    command_name, source_file, destination_path = command_parts
    if command_name != "mv":
        return
    if destination_path.endswith(("/", "\\")):
        file_name = os.path.basename(source_file)
        destination_path = os.path.join(destination_path, file_name)
    destination_folder = os.path.dirname(destination_path)
    if destination_folder:
        os.makedirs(destination_folder, exist_ok=True)
    with (
        open(source_file, "rb") as file_in,
        open(destination_path, "wb") as file_out,
    ):
        file_out.write(file_in.read())
    os.remove(source_file)
