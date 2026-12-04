import os


def move_file(command: str) -> None:
    parth = command.split(" ")
    try:
        with open(parth[1], "r") as file_out:
            text_file = file_out.read()
            directs = parth[2].split("/")
            for direct in range(len(directs) - 1):
                directory = "/".join(directs[0:direct + 1])
                if not os.path.exists(directory):
                    os.mkdir(directory)
            with open(parth[2], "w") as file_in:
                file_in.write(text_file)
        os.remove(parth[1])
    except FileNotFoundError:
        pass
