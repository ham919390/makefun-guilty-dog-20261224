#!/usr/bin/env python3
"""Caught Red-Pawed: copy the guilty-dog picture to the output folder.

Stdlib only, so the grader's bare Python 3.13 can run it. The picture
itself (entry.png, beside this file) was generated with an image model
and downscaled by gen.py; this entrypoint just delivers it.
"""

import os
import shutil
import sys


def output_dir():
    """Where the grader wants entry.png: MAKEFUN_OUTPUT_DIR or /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def source_png():
    """entry.png sits beside main.py in the repository."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def main():
    src = source_png()
    if not os.path.isfile(src):
        print(f"missing {src}", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, "entry.png")
    shutil.copyfile(src, dest)
    size = os.path.getsize(dest)
    print(f"wrote {dest} ({size} bytes)")
    if size > 1048576:
        print("entry.png exceeds 1 MiB gate", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
