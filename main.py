#!/usr/bin/env python3
"""The Robot Vacuum's Funniest Excuse — one line, the vacuum's own voice.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic: same bytes on every run, no network, no input read.
"""

import os

LINE = "You moved the chair two centimetres. My entire map is now fiction, and that spot no longer exists."
# Spelled "centimetres", not "cm": the vacuum speaks in full words, and the
# longer spelling makes the two-centimetre move feel even smaller — and the
# catastrophe even bigger.


def main() -> None:
    # The gate wants 1-120 characters of real text: fail loudly, never write
    # a blank or over-long file.
    if not 1 <= len(LINE) <= 120 or not LINE.strip():
        raise ValueError("entry line fails the 1-120 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
