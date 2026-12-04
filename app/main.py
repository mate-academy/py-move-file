import os


def move_file(command: str) -> None:
    command_parts = command.split(" ")
    if command_parts[0] != "mv" or len(command_parts) != 3:
        return
    destination = command_parts[2]
    if destination.endswith("/"):
        destination = os.path.join(
            destination, os.path.basename(command_parts[1])
        )
    try:
        with open(command_parts[1], "r") as file_out:
            text_file = file_out.read()
        directs = destination.split("/")
        for direct in range(len(directs) - 1):
            directory = os.path.join(*directs[0:direct + 1])
            if not os.path.exists(directory):
                os.mkdir(directory)
        with open(destination, "w") as file_in:
            file_in.write(text_file)
        os.remove(command_parts[1])
    except FileNotFoundError:
        pass
