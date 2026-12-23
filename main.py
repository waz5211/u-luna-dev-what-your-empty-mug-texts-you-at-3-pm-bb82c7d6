#!/usr/bin/env python3
"""What Your Empty Mug Texts You at 3 PM.

Writes one short text message from an empty desk mug to /output/entry.txt.
"""

import os

LINE = (
    "hey. ur mug. dry since 11:04, ring stain setting in, watched u "
    "refill ur water bottle twice. it's 3pm — coffee pls or i leave "
    "rings on everything u love"
)


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text
    assert len(text) < 160, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    print(text)
    print(f"({len(text)} characters -> {path})")


if __name__ == "__main__":
    main()
