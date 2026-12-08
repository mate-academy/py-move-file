import os


def move_file(command: str) -> None:
    my_command = command.split(" ")

    if len(my_command) == 3 and my_command[0] == "mv":
        com, current_file, new_file = my_command

        if "/" in new_file:

            if new_file.endswith("/"):
                new_file = os.path.join(new_file, current_file.split("/")[-1])

            path_parts = new_file.split("/")

            path = ""
            for part in path_parts[0:len(path_parts) - 1]:
                path = os.path.join(path, part)
                if os.path.exists(path):
                    continue
                os.mkdir(path)

        with open(current_file, "r") as file:
            data = file.read()

        with open(new_file, "w") as file:
            file.write(data)

        os.remove(current_file)
