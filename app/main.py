import os


def move_file(command: str) -> None:
    command_parts = command.split(" ")
    if command_parts[0] != "mv" or len(command_parts) != 3:
        return
    name, directory = command_parts[1], command_parts[2]
    if directory[-1] == "/":
        directory = directory + os.path.basename(name)
    list_of_directory = directory.split("/")
    current_path = ""
    for element in list_of_directory[:-1]:
        current_path = os.path.join(current_path, element)
        if not os.path.exists(current_path):
            os.mkdir(current_path)
    if name == directory:
        return
    with open(name, "rb") as file_in, open(directory, "wb") as file_out:
        file_out.write(file_in.read())
    os.remove(name)
