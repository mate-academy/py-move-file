import os


def move_file(command: str) -> None:
    command_list = command.split()
    if (len(command_list) != 3
            or command_list[0] != "mv"
            or command_list[1] == command_list[2]):
        return
    directory_list = command_list[2].split("/")
    len_directory = len(directory_list)
    actual_directory = ""
    for index, directory in enumerate(directory_list):
        if index == len_directory - 1:
            created_file = command_list[2]
            if directory == "":
                created_file += command_list[1].split("/")[-1]
            with (open(created_file, "w") as new_file,
                  open(command_list[1], "r") as old_file):
                new_file.write(old_file.read())
            os.remove(command_list[1])
            return
        actual_directory = os.path.join(actual_directory, directory)
        os.makedirs(actual_directory, exist_ok=True)
