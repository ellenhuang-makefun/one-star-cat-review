#!/usr/bin/env python3
"""One-Star Review, Written by the Cat - make.fun one-line entry.

Writes a single one-star review, in the voice of a house cat, of its
owner's work-from-home setup, to entry.txt.
The line is exactly one sentence, 21 words, 108 characters.
The bounty gate only requires 1-130 characters of UTF-8 text; the
brief asks for roughly 20 words, which this line meets closely.
"""

import os

ENTRY = "One star: I left a hairball on his warm printer as my performance review, and he still gave himself a raise."

# The grader runs the program with /output mounted; OUTPUT_DIR only
# exists so the entry can be tested locally without that mount.
OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def check_entry(text: str) -> None:
    """Fail fast if the line breaks the bounty gate."""
    assert 1 <= len(text) <= 130, "entry must be 1-130 characters"
    assert text.count(".") == 1 and text.endswith("."), "entry must be exactly one sentence"


def main() -> None:
    check_entry(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
