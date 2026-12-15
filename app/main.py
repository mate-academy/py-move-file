import os


def move_file(command: str) -> None:
    splitted_command = command.split()
    if (
        len(splitted_command) == 3
        and splitted_command[0] == "mv"
    ):
        splitted_dir_arr = splitted_command[2].split("/")[:-1]

        if splitted_dir_arr:
            os.makedirs(os.path.join(*splitted_dir_arr), exist_ok=True)

        if splitted_command[2].endswith("/"):
            destination_path = os.path.join(
                splitted_command[2], os.path.basename(splitted_command[1])
            )
        else:
            destination_path = splitted_command[2]

        with open(splitted_command[1], "r") as file_in, open(
            destination_path, "w"
        ) as file_out:
            file_out.write(file_in.read())

        os.remove(splitted_command[1])
