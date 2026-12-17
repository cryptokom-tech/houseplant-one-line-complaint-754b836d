#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint.

Writes one funny line - the text message a houseplant sends its owner
after a week without water - to /output/entry.txt.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 160
characters, not only white space. This program checks its own line
against that gate before writing, then reads the file back to verify
the write landed byte for byte.
"""
import os
import sys

LINE = "Day 7, no water. I just watched you drink a whole glass of it and felt personally attacked."

OUT = "/output/entry.txt"


def main():
    if not (1 <= len(LINE) <= 160) or not LINE.strip():
        print("gate: line fails 1-160 char check", file=sys.stderr)
        sys.exit(1)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read-back verify: the file must hold exactly the line we meant.
    with open(OUT, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        print("verify: read-back mismatch", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
