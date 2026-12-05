"""Cutest Cat Photo Contest entry.

Copies the entry picture (entry.png, shipped beside this file) to
/output/entry.png, the path the make.fun gate checks.

Standard library only. No network, no secrets, no reading outside
this repository.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.png")

MAX_BYTES = 1_048_576
MAX_PIXELS = 1024


def png_dimensions(path):
    """Return (width, height) of a PNG by reading its IHDR chunk."""
    with open(path, "rb") as fh:
        header = fh.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError("PNG has no IHDR chunk")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    return width, height


def main():
    if not os.path.isfile(SOURCE):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1

    os.makedirs(DEST_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)

    size = os.path.getsize(DEST)
    width, height = png_dimensions(DEST)
    with open(DEST, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()

    print(f"wrote {DEST}")
    print(f"size: {size} bytes (limit {MAX_BYTES})")
    print(f"dimensions: {width}x{height} (limit {MAX_PIXELS}x{MAX_PIXELS})")
    print(f"sha256: {digest}")

    if size > MAX_BYTES:
        print("FAIL: entry.png exceeds the 1 MiB gate", file=sys.stderr)
        return 1
    if width > MAX_PIXELS or height > MAX_PIXELS:
        print("FAIL: entry.png exceeds the 1024x1024 gate", file=sys.stderr)
        return 1

    print("gate: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
