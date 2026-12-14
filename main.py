#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You -- make.fun program/v1 entry.

Writes one line -- a phone battery at 3% delivering its verdict -- to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Deterministic: the same line on every run, no network, no clock, no
randomness. The output file is left readable by every user (mode 0644);
the output directory itself is never chmodded.
"""

import os

LINE = (
    "3% left. Boarding pass, ride home, or one last check of "
    "your ex's story \u2014 choose like an adult."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
