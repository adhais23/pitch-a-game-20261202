#!/usr/bin/env python3
"""Write the one-line game pitch to /output/entry.txt.

The pitch is a fixed string: deterministic output, so two runs of this
program produce the same file. The line is 135 characters, inside the
competition gate of 1 to 140 characters.
"""

import os

ENTRY = "LOST & FOUND: run the lost-property office of a time-travel agency \u2014 return one item to the wrong century, and history rewrites itself."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
