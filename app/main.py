import os


def move_file(command: str) -> None:
    # Splitting command into three pieces
    try:
        command_name, file_in, file_out = command.split()
    except ValueError:
        return
    # Checking if command is right and if file exists
    if command_name != "mv" or not os.path.isfile(file_in):
        return
    # Destination is a directory
    if file_out.endswith("/"):
        file_out = os.path.join(
            file_out,
            os.path.basename(file_in)
        )
    # Creating directory if needed
    if "/" in file_out:
        current_directory = ""
        for part in file_out.split("/")[:-1]:
            current_directory = os.path.join(current_directory, part)

            if not os.path.exists(current_directory):
                os.mkdir(current_directory)
    # Reading
    with open(file_in, "r") as source_file:
        content = source_file.read()
    # Writing
    with open(file_out, "w") as destination_file:
        destination_file.write(content)
    # Deleting
    os.remove(file_in)
