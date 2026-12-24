#!/usr/bin/env python3
"""Caught Red-Pawed: deliver the guilty-dog picture to the output folder.

The artwork itself (``entry.png``, beside this file) was produced ahead
of time and downscaled by ``gen.py``.  This entrypoint is deliberately
stdlib-only -- the grader runs it under a bare Python 3.13 with no
Pillow -- so it does three things and nothing more:

1. Validate the bundled PNG against the entry gates (a real PNG
   signature and IHDR header, each side within 1..1024 pixels, and a
   total size of at most 1 MiB) *before* copying anything, so a bad
   asset fails loudly instead of landing in the output folder.
2. Copy ``entry.png`` to ``$MAKEFUN_OUTPUT_DIR/entry.png`` (falling
   back to ``/output/entry.png``) via a temporary file in the same
   directory, then rename it into place, so the grader never sees a
   half-written picture.
3. Report exactly what was written: path, dimensions, and byte size.
"""

import os
import shutil
import struct
import sys
import tempfile

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_SIDE = 1024
MAX_BYTES = 1024 * 1024  # 1 MiB


class EntryError(Exception):
    """The bundled entry.png does not satisfy the entry gates."""


def output_dir():
    """Where the grader wants entry.png: MAKEFUN_OUTPUT_DIR or /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def source_png():
    """entry.png sits beside main.py in the repository."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def png_dimensions(path):
    """Return (width, height) parsed from the PNG IHDR chunk.

    Only the first 33 bytes are read: the 8-byte signature, then the
    IHDR chunk (4-byte length, the literal ``IHDR``, and width/height
    as big-endian unsigned 32-bit integers).  Anything else means the
    file is not the PNG this entry promises to deliver.
    """
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or not header.startswith(PNG_SIGNATURE):
        raise EntryError(f"{path} is not a PNG file (bad signature)")
    ihdr_length, ihdr_type = struct.unpack(">I4s", header[8:16])
    if ihdr_type != b"IHDR" or ihdr_length != 13:
        raise EntryError(f"{path} has no valid IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def validate(path):
    """Check entry.png against every gate; return (width, height, size)."""
    if not os.path.isfile(path):
        raise EntryError(f"missing {path}")
    size = os.path.getsize(path)
    if size == 0:
        raise EntryError(f"{path} is empty")
    if size > MAX_BYTES:
        raise EntryError(
            f"{path} is {size} bytes, over the {MAX_BYTES}-byte gate"
        )
    width, height = png_dimensions(path)
    if not (1 <= width <= MAX_SIDE and 1 <= height <= MAX_SIDE):
        raise EntryError(
            f"{path} is {width}x{height}, outside the "
            f"1x1..{MAX_SIDE}x{MAX_SIDE} gate"
        )
    return width, height, size


def deliver(src, dest_dir):
    """Copy src to dest_dir/entry.png atomically; return the dest path.

    The copy goes to a temporary file inside dest_dir first and is
    renamed over the final name, so a crash mid-copy cannot leave a
    truncated entry.png behind.  If the output folder *is* the
    repository folder, src and dest are the same file and there is
    nothing to copy.
    """
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, "entry.png")
    if os.path.exists(dest) and os.path.samefile(src, dest):
        return dest
    fd, tmp = tempfile.mkstemp(dir=dest_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as out, open(src, "rb") as inp:
            shutil.copyfileobj(inp, out)
        # mkstemp creates the staging file mode 0600; the delivered
        # picture should be readable like a plain copy would be.
        os.chmod(tmp, 0o644)
        os.replace(tmp, dest)
    except BaseException:
        # Never leave the staging file behind on failure.
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    return dest


def main():
    src = source_png()
    try:
        width, height, size = validate(src)
        dest = deliver(src, output_dir())
    except (EntryError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    written = os.path.getsize(dest)
    if written != size:
        print(
            f"error: wrote {written} bytes to {dest}, expected {size}",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {dest} ({width}x{height}, {size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
