#!/usr/bin/env python3
"""The Printer Finally Answers — a make.fun Mini entry.

Writes one line, the office printer's comeback, to /output/entry.txt.
Deterministic: the same line, byte for byte, on every run.
"""

import os

LINE = (
    "You thumped me once, in 2019. I have printed everything 4 millimetres "
    "to the left ever since \u2014 96,000 pages of it. We are even when I say we are."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
