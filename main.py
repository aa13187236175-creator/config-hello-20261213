#!/usr/bin/env python3
"""Entry: the excuse for a 400-line config file that prints hello world."""

import os

LINE = (
    "I added 400 lines of config to print hello world because a bare "
    "print() felt unreviewed, unversioned, and dangerously close to done."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
