#!/usr/bin/env python3
"""Write the single data2 one-liner to /output/entry.txt."""

import os

ENTRY = (
    "I renamed every variable data2 so Ctrl+F now highlights the whole "
    "file and calls it a search result."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
