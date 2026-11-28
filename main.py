#!/usr/bin/env python3
"""Sum up 27 November 2026 world news in one image.

The image is bundled in this repository as entry.png (1024x1024,
127128 bytes, created 2026-11-28 from verified news of 27 Nov 2026).
This program only copies those exact bytes to /output/entry.png,
using only the Python standard library, with no network access.
Running it twice writes identical bytes.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = "/output"
OUT = os.path.join(OUT_DIR, "entry.png")

def main():
    if not os.path.exists(SRC):
        print(f"missing bundled image: {SRC}", file=sys.stderr)
        return 1
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, OUT)
    print(f"wrote {OUT}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
