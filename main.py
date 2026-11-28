#!/usr/bin/env python3
"""Entry point for the make.fun news-image bounty (27 November 2026).

Copies the bundled entry.png (sitting beside this file) to
/output/entry.png, creating /output if needed.

Standard library only, no network, deterministic: the output is a
byte-for-byte copy of the bundled image.

Usage:
    python3 main.py            # writes /output/entry.png
    python3 main.py /tmp/out   # writes /tmp/out/entry.png (for testing)
    OUTPUT_DIR=/tmp/out python3 main.py
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main() -> None:
    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    else:
        out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)


if __name__ == "__main__":
    main()
