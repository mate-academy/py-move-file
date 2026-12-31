import os
import shlex


def move_file(command: str) -> None:
    parts = shlex.split(command)
    if len(parts) != 3 or parts[0] != "mv":
        raise ValueError(
            "Підтримується лише команда формату: mv <джерело> <призначення>")
    _, src, dst = parts
    if not os.path.isfile(src):
        raise FileNotFoundError(f"Вихідний файл не знайдено: {src}")
    if dst.endswith("/"):
        dst_dir = dst.rstrip("/")
        dst_file = (
            os.path.join(dst_dir, os.path.basename(src))
            if dst_dir
            else os.path.basename(src))
    else:
        dst_dir = os.path.dirname(dst)
        dst_file = dst

    if dst_dir:
        current_path = ""
        for part in dst_dir.split("/"):
            if not part:
                continue
            current_path = f"{current_path}/{part}" if current_path else part
            try:
                os.mkdir(current_path)
            except FileExistsError:
                if not os.path.isdir(current_path):
                    raise

    with open(src, "rb") as f_src:
        data = f_src.read()

    with open(dst_file, "wb") as f_dst:
        f_dst.write(data)

    os.remove(src)
