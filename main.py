#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — writes one warning label to /output/entry.txt.

One line, at most 25 words, funny and painfully accurate, printable on the box
of a human being.
"""

import os

ENTRY = "WARNING: Contains one human. Will ignore instructions, lose keys, and require food, sleep, and attention at irregular intervals."

def main():
    # The gate wants 1-180 UTF-8 characters, not only whitespace, on a single line;
    # the brief caps it at 25 words. Validate before writing so a bad label
    # fails loudly here instead of silently failing the gate in the sandbox.
    stripped = ENTRY.strip()
    if stripped != ENTRY:
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not 1 <= len(ENTRY) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(ENTRY)}")
    words = ENTRY.split()
    if len(words) > 25:
        raise ValueError(f"entry must be at most 25 words, got {len(words)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read it back: the file on disk must be byte-identical to the entry.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        if f.read() != ENTRY:
            raise ValueError("written entry does not match")

if __name__ == "__main__":
    main()
