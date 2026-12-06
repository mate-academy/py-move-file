import os


def create_dirs(full_path: str) -> None:
    split_path = full_path.split("/")

    if full_path[-1] != "/":
        split_path = split_path[:-1]

    if split_path:
        os.makedirs(
            os.path.join(*split_path),
            exist_ok=True
        )


def move_file(command: str) -> None:
    split_command = command.split()
    if len(split_command) == 3:
        if split_command[0] == "mv":
            with open(split_command[1], "r") as file:
                data = file.readlines()
            os.remove(split_command[1])

            create_dirs(split_command[2])

            full_path = split_command[2]
            if full_path[-1] == "/":
                full_path = os.path.join(
                    split_command[2],
                    split_command[1].split("/")[-1]
                )

            with open(full_path, "w") as file:
                file.write("".join(data))
