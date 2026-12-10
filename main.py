#!/usr/bin/env python3
"""One-line story entry: writes exactly one line to /output/entry.txt.

Stdlib-only, deterministic: the same line on every run.
"""

import os

STORY = "When the librarian asked which book he wanted, the boy chose the one his father had borrowed and never returned, and she stamped it in his name instead."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY + "\n")


if __name__ == "__main__":
    main()
