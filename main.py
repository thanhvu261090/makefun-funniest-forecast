#!/usr/bin/env python3
"""Funniest Forecast for a City That Isn't — make.fun entry.

Validates the one-line forecast (a single line, 1-120 characters) and
writes it to /output/entry.txt, then reads it back to confirm.
Python 3 standard library only; no network, no third-party imports.
"""

import os
import sys

ENTRY = (
    "Tomorrow in Blorpville: sunny, 24 degrees, and a 90% chance "
    "of rain falling only on people who just washed their cars."
)

MAX_CHARS = 120


def main() -> int:
    if not ENTRY.strip():
        print("error: entry is empty", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(ENTRY) > MAX_CHARS:
        print(
            f"error: entry is {len(ENTRY)} characters, over the "
            f"{MAX_CHARS}-character limit",
            file=sys.stderr,
        )
        return 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read().rstrip("\n")

    if written != ENTRY:
        print("error: written entry does not match", file=sys.stderr)
        return 1

    print(f"OK: {len(ENTRY)} characters, one line")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
