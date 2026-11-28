#!/usr/bin/env python3
"""Entry point for make.fun news-image-20261128 (@fahimasl, GLOBE ATLAS).

Copies the pre-rendered entry.png (produced by gen_image.py, a PIL
renderer that is NOT run here) into $MAKEFUN_OUTPUT_DIR after verifying
it is a whole 1024x1024 PNG of at most 1 MiB. Standard library only, so
it runs in the grader's bare python3.13 image with no third-party
packages and no network.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return fail("MAKEFUN_OUTPUT_DIR is not set")
    if not os.path.isfile(SRC):
        return fail("entry.png is missing from the repository")
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        return fail("entry.png is %d bytes, over the 1 MiB limit" % size)
    with open(SRC, "rb") as handle:
        head = handle.read(33)
    if head[:8] != PNG_MAGIC:
        return fail("entry.png does not start with the PNG magic bytes")
    if head[12:16] != b"IHDR":
        return fail("entry.png first chunk is not IHDR")
    width, height = struct.unpack(">II", head[16:24])
    if (width, height) != (1024, 1024):
        return fail("entry.png is %dx%d, expected 1024x1024" % (width, height))
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    if os.path.getsize(dest) != size:
        return fail("copied entry.png does not match the source size")
    print("copied entry.png (%d bytes, 1024x1024) to %s" % (size, dest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
