import os


def create_dirs(full_path):
    split_path = full_path.split("/")[:-1]

    if split_path:
        os.makedirs(
            '/'.join([node for node in split_path]),
            exist_ok=True
        )


def move_file(command: str) -> None:
    split_command = command.split()
    if split_command[0] == "mv" and len(split_command) == 3:
        with open(split_command[1], "r") as file:
            data = file.readlines()

        os.remove(split_command[1])

        create_dirs(split_command[2])

        with open(split_command[2], "w") as file:
            file.write("".join(data))
