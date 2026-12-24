"""A cat secretly running a Christmas bakery: picture entry."""

import os
import shutil

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def main() -> None:
    assert os.path.getsize(SOURCE) <= 1_048_576, "the picture must fit 1 MiB"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, "/output/entry.png")


if __name__ == "__main__":
    main()
