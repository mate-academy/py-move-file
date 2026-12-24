import os


def move_file(command: str) -> None:
    data = command.split(" ")

    if len(data) != 3 or data[0] != "mv":
        return

    _, input_file, output_file = data

    if output_file[-1] == "/":
        os.makedirs(output_file, exist_ok=True)
        output_file = os.path.join(output_file, os.path.basename(input_file))
    else:
        end_dir = os.path.dirname(output_file)
        if end_dir:
            os.makedirs(end_dir, exist_ok=True)

    with open(input_file, "r") as file_in:
        content = file_in.read()

    with open(output_file, "w") as file_out:
        file_out.write(content)

    os.remove(input_file)
