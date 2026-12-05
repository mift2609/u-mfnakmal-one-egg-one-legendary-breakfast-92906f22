#!/usr/bin/env python3
"""One Egg, One Legendary Breakfast.

Writes the finished breakfast photograph to /output/entry.png.
The image is a 1024x1024 JPEG (272,191 bytes, under the 1 MiB cap)
of a single-egg omelette rose plated with sourdough, cherry
tomatoes, herbs and chilli oil. Stdlib only, deterministic.
"""

import os
import shutil

# The image ships in the repository so the program is deterministic:
# same input file, same output bytes, every run.
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "breakfast.jpg")
MAX_BYTES = 1_048_576


def main() -> None:
    if not os.path.exists(SRC):
        raise SystemExit("breakfast.jpg missing from the repository")
    if os.path.getsize(SRC) > MAX_BYTES:
        raise SystemExit("breakfast image exceeds the 1 MiB cap")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, "/output/entry.png")


if __name__ == "__main__":
    main()
