import os
from typing import Self, Any


class MoveFile:
    def __init__(
        self,
        file_name: str,
        new_file_name: str,
        new_position: list[str],
    ) -> None:
        self.file_name = file_name
        self.new_file_name = new_file_name
        self.new_position = new_position

    def __enter__(
        self,
    ) -> Self:
        current_path = ""

        for new_dir in self.new_position:
            if not new_dir:
                continue

            current_path = os.path.join(current_path, new_dir)

            if not os.path.exists(current_path):
                os.mkdir(current_path)

        destination = os.path.join(current_path, self.new_file_name)

        with (
            open(self.file_name, "r") as old_file,
            open(destination, "w") as new_file
        ):
            new_file.write(old_file.read())

        return self

    def __exit__(
        self,
        exc_type: Any,
        exc_val: Any,
        exc_tb: Any,
    ) -> bool:
        if exc_type is None and os.path.exists(self.file_name):
            os.remove(self.file_name)

        return False
