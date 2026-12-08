#!/usr/bin/env python3
"""Write the single data2 one-liner to /output/entry.txt."""

import os

ENTRY = (
    "I renamed every variable to data2. data1 is still running "
    "production. I was told never to touch production."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
