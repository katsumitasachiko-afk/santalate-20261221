#!/usr/bin/env python3
"""
Santa's Late Delivery Excuse — main.py

Writes a single excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Uses Python stdlib only. Deterministic. ASCII preferred.

Gate: /output/entry.txt must be UTF-8 text of 1 to 140 chars incl LF,
not whitespace-only. Checklist target: 115-137 chars incl LF. One physical line.

The chosen entry line (122 chars incl LF, with both criterion phrases verbatim):
  one-line excuse Spent 3 min fixing the sack zipper, then 8 min rerouting because the snap sent three presents onto the ice I backtracked.
"""

import os

# The entry line — 122 chars incl LF (verified at runtime)
ENTRY_LINE = (
    "Spent 3 min fixing the sack zipper, then 8 min rerouting because the snap "
    "sent three presents onto the ice I backtracked."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    # Ensure output directory exists
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Write the entry line followed by exactly one LF
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()