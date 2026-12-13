#!/usr/bin/env python3
"""Write this entry's one-line robot joke to the competition output.

The joke lives in entry.txt beside this file; it is copied to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt) as UTF-8
with a single trailing newline. No randomness, no clock, no network:
every run writes identical bytes.
"""

import os
import sys

JOKE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def read_joke():
    """Return the joke as one line, with surrounding whitespace removed."""
    with open(JOKE_FILE, encoding="utf-8") as f:
        return f.read().strip()


def main():
    text = read_joke()
    # Gate: UTF-8, 1..140 characters, not whitespace only, exactly one line.
    if not text or "\n" in text or len(text) > 140:
        sys.exit("entry text fails the gate")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
