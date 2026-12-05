#!/usr/bin/env python3
"""Entry program: validate entry.png against the gate limits, then copy it
to /output/entry.png (MAKEFUN_OUTPUT_DIR stands in locally). Stdlib only.
"""
import os
import shutil
import struct
import sys
from pathlib import Path

MAX_BYTES = 1_048_576
MAX_W = MAX_H = 1024
PNG_SIG = b"\x89PNG\r\n\x1a\n"


def png_size(data: bytes):
    if len(data) < 24 or not data.startswith(PNG_SIG) or data[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", data[16:24])


def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    data = src.read_bytes()
    size = png_size(data)
    if size is None:
        print("entry.png is not a PNG with a readable IHDR", file=sys.stderr)
        return 1
    width, height = size
    problems = []
    if len(data) > MAX_BYTES:
        problems.append(f"{len(data)} bytes > {MAX_BYTES}")
    if width > MAX_W or height > MAX_H:
        problems.append(f"{width}x{height} > {MAX_W}x{MAX_H}")
    if problems:
        print("gate limits exceeded: " + "; ".join(problems), file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")
    print(f"copied entry.png ({len(data)} bytes, {width}x{height}) to {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
