#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Cat at 3 A.M.

Writes exactly one line (<= 120 chars) to /output/entry.txt: the
text your cat would send you at 3 A.M.
"""
import os

LINE = (
    "hi. it's 3 a.m. the hallway moved, so I live on your pillow "
    "now. breakfast can end this peacefully."
)
CAP = 120

# Revision guard: one unpadded line only, so the judge reads exactly
# the text the cat would send.
assert "\n" not in LINE, "entry must stay a single line"
assert LINE.strip() == LINE, "no padding around the line"


def main():
    assert 1 <= len(LINE) <= CAP, f"line is {len(LINE)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
