#!/usr/bin/env python3
"""Cutest Cat Picture Showdown — make.fun entry.

Writes one AI-generated cat picture to /output/entry.png.

The picture itself is bundled in this repository as ``cat.jpg``: a tiny
orange tabby kitten in a hand-knitted cream scarf, sitting in a pile of
golden autumn leaves with one little paw raised, in warm golden-hour
light. The program only uses the Python standard library, so it runs in
the grader sandbox with no extra dependencies.

The program:
  1. Locates ``cat.jpg`` next to this script (never writes into the repo).
  2. Checks the file is a whole JPEG and reads its dimensions from the
     SOF marker, so it can refuse a file that would fail the gate.
  3. Writes the bytes unchanged to ``/output/entry.png`` and re-checks
     the written file against the gate: at most 1 MiB and at most
     1024 x 1024 pixels.
"""

import os
import struct
import sys

# Gate limits from the competition rules.
MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024

SOURCE_NAME = "cat.jpg"
OUTPUT_PATH = "/output/entry.png"


def read_jpeg_dimensions(data):
    """Return (width, height) of a JPEG by scanning for its SOF marker.

    Raises ValueError if the data is not a well-formed JPEG.
    """
    if len(data) < 4 or data[0] != 0xFF or data[1] != 0xD8:
        raise ValueError("not a JPEG: missing SOI marker")
    pos = 2
    while pos + 9 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError("not a JPEG: bad marker at offset %d" % pos)
        marker = data[pos + 1]
        # Standalone markers have no length field; skip them.
        if marker in (0x01, 0xD0, 0xD1, 0xD2, 0xD3, 0xD4, 0xD5, 0xD6, 0xD7):
            pos += 2
            continue
        if pos + 4 > len(data):
            raise ValueError("not a JPEG: truncated segment")
        segment_length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if segment_length < 2 or pos + 2 + segment_length > len(data):
            raise ValueError("not a JPEG: bad segment length")
        # SOF0 (0xC0), SOF1 (0xC1) and SOF2 (0xC2) carry the dimensions.
        if marker in (0xC0, 0xC1, 0xC2):
            if segment_length < 7:
                raise ValueError("not a JPEG: short SOF segment")
            height, width = struct.unpack(
                ">HH", data[pos + 5:pos + 9])
            return width, height
        # Start of scan: image data follows, no more headers to read.
        if marker == 0xDA:
            raise ValueError("not a JPEG: no SOF marker before scan data")
        pos += 2 + segment_length
    raise ValueError("not a JPEG: no SOF marker found")


def check_gate(data, width, height):
    """Refuse any image that would fail the competition gate."""
    problems = []
    if len(data) > MAX_BYTES:
        problems.append(
            "file is %d bytes, over the 1 MiB limit" % len(data))
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        problems.append(
            "image is %dx%d, over the 1024x1024 limit" % (width, height))
    if problems:
        raise ValueError("gate check failed: " + "; ".join(problems))


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(script_dir, SOURCE_NAME)

    with open(source_path, "rb") as handle:
        data = handle.read()

    width, height = read_jpeg_dimensions(data)
    check_gate(data, width, height)

    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)

    # Re-read what was written and confirm the gate once more.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    written_width, written_height = read_jpeg_dimensions(written)
    check_gate(written, written_width, written_height)

    print("Wrote %s: %dx%d JPEG, %d bytes"
          % (OUTPUT_PATH, written_width, written_height, len(written)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
