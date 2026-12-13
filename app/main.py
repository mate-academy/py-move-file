import os

from app.move_file import MoveFile


def move_file(
    command: str,
) -> None:
    cut_command = command.split()

    if (
        len(cut_command) != 3
        or cut_command[0] != "mv"
    ):
        return

    _, file_name, new_path = cut_command

    if new_path.endswith("/"):
        new_position = new_path.split("/")[:-1]
        new_file_name = os.path.basename(file_name)

    else:
        parst = new_path.split("/")
        new_position = parst[:-1]
        new_file_name = parst[-1]

    with MoveFile(
        file_name=file_name,
        new_file_name=new_file_name,
        new_position=new_position,
    ):
        pass
