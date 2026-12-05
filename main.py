#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one line -- a prediction/roast about what AI does to a tax
accountant's job by 2027 -- to /output/entry.txt.
"""

import os

ENTRY = (
    "By 2027 my AI files the client's return, finds the glovebox receipt, "
    "and asks why the van's mileage puts the driver in two towns at once."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    # Gate check: the entry must be 1-140 characters of UTF-8 text.
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-140")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    tmp_path = os.path.join(OUTPUT_DIR, ".entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
