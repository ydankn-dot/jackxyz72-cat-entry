#!/usr/bin/env python3
"""Describe Your Cat in One Line.

Writes a single line describing one very particular cat to
/output/entry.txt. Deterministic: no clock, no network, no input files.
The line itself is the entry; this program only delivers it.
"""

import os

LINE = (
    "My nine-kilo orange tabby Milo wakes me at 4 a.m. by sitting on my face, "
    "then audits the kitchen counter like a health inspector who "
    "fines me in knocked-over mugs."
)


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
