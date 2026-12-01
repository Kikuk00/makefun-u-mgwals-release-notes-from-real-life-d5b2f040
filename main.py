#!/usr/bin/env python3
"""Release Notes From Real Life.

Writes a single line — a brutally honest changelog entry for an everyday
minor life bug: the sock that vanished from the drawer — to
/output/entry.txt.

Python 3.13, standard library only. Deterministic: the same line every run.
"""

import os

LINE = (
    "v1.7.3: Patched sock drawer; "
    "one sock still missing since March, presumed dead."
)

OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_PATH, "entry.txt")


def main() -> None:
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-160
    # characters, not only whitespace.
    assert 1 <= len(LINE) <= 160 and LINE.strip(), "entry line fails the gate"
    os.makedirs(OUTPUT_PATH, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
