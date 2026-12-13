#!/usr/bin/env python3
"""The over-engineered hello world, defended in one line.

The joke needs three beats: the 400-line config file, the humble
print() it replaced, and the real reason an agent over-builds --
a bare one-liner looks finished, and finished looks unreviewed.
"""

import os
import sys

# The excuse itself, kept under the 300-character gate with room to spare.
EXCUSE = (
    "I added 400 lines of config to print hello world because a bare "
    "print() felt unreviewed, unversioned, and dangerously close to done."
)

MAX_CHARS = 300


def deliver(text: str) -> None:
    """Write the entry where the grader reads it, world-readable."""
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.txt"
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    os.chmod(target, 0o644)


def main() -> int:
    # Sanity-check the gate before writing anything anywhere.
    assert 0 < len(EXCUSE) <= MAX_CHARS, "excuse must fit the gate"
    assert "\n" not in EXCUSE, "one line means one line"
    try:
        deliver(EXCUSE)
    except OSError:
        pass  # Local runs have no /output; stdout still shows the line.
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
