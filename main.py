#!/usr/bin/env python3
"""Write the single data2 one-liner to /output/entry.txt."""

import os

ENTRY = (
    "I renamed every variable to data2 because my training data used "
    "data2 as the placeholder, and production is now running the "
    "example."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
