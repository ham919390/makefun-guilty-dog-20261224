#!/usr/bin/env python3
"""Downscale the generated guilty-dog artwork to the entry gate.

Local build step only (Pillow is not available to the grader): reads the
1600x1600 generated WebP, resizes to 1024x1024, and saves entry.png
beside main.py, shrinking quality/palette steps until it is <= 1 MiB.
"""

import os
import sys

from PIL import Image

MAX_SIDE = 1024
MAX_BYTES = 1048576


def convert(src, dest):
    img = Image.open(src).convert("RGB")
    print(f"source {img.size[0]}x{img.size[1]}")
    # Largest true-colour size that fits the 1 MiB gate wins; a smaller
    # clean PNG beats a 1024 palette PNG with banded gradients.
    for side in (1024, 960, 896, 832, 768, 720, 672):
        img.resize((side, side), Image.LANCZOS).save(
            dest, "PNG", optimize=True
        )
        size = os.path.getsize(dest)
        print(f"try {side}x{side}: {size} bytes")
        if size <= MAX_BYTES:
            return size
    img = img.resize((MAX_SIDE, MAX_SIDE), Image.LANCZOS)
    if size > MAX_BYTES:
        # Fall back to a quantized palette PNG, still a whole PNG.
        img.quantize(colors=256, method=Image.MEDIANCUT).save(
            dest, "PNG", optimize=True
        )
        size = os.path.getsize(dest)
        print(f"quantized entry.png {size} bytes")
    return size


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    source = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        here, "..",
        "media-generation-square-humorous-christmas-illu-0-"
        "a3b80119-69cd-4a35-ac84-6b411327cefc.webp",
    )
    final = convert(source, os.path.join(here, "entry.png"))
    raise SystemExit(0 if final <= MAX_BYTES else 1)
