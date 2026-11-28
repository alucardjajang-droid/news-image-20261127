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
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main() -> None:
    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    else:
        out_dir = os.environ.get("OUTPUT_DIR", "/output")
    if not os.path.isfile(SRC):
        raise SystemExit(f"error: bundled image missing: {SRC}")
    with open(SRC, "rb") as f:
        signature = f.read(8)
    if signature != b"\x89PNG\r\n\x1a\n":
        raise SystemExit(f"error: bundled file is not a valid PNG: {SRC}")
    size = os.path.getsize(SRC)
    if size > 1048576:
        raise SystemExit(f"error: bundled image exceeds 1 MiB: {size} bytes")
    with open(SRC, "rb") as f:
        header = f.read(24)
    if len(header) < 24 or header[12:16] != b"IHDR":
        raise SystemExit(f"error: bundled PNG has no IHDR chunk: {SRC}")
    width, height = struct.unpack(">II", header[16:24])
    if width > 1024 or height > 1024:
        raise SystemExit(
            f"error: bundled image exceeds 1024x1024: {width}x{height}"
        )
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)


if __name__ == "__main__":
    main()
