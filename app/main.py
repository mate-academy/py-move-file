import os


def move_file(command: str) -> None:
    command_parts = command.split(" ")
    if len(command_parts) != 3:
        return
    action, name, directory = command_parts
    if action != "mv":
        return
    if directory[-1] == "/":
        directory = directory + os.path.basename(name)
    list_of_directory = directory.split("/")
    if directory.startswith("/"):
        current_path = "/"
    else:
        current_path = ""
    for element in list_of_directory[:-1]:
        if not element:
            continue
        current_path = os.path.join(current_path, element)
        if not os.path.exists(current_path):
            os.mkdir(current_path)
    if name == directory:
        return
    with open(name, "rb") as file_in, open(directory, "wb") as file_out:
        file_out.write(file_in.read())
    os.remove(name)
