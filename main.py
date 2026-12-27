#!/usr/bin/env python3
"""The Stuffing Pawprints Lead to Her Tail.

Writes one image to /output/entry.png: an orange tabby sitting primly
beside an emerald sofa she definitely never touched, while a trail of
white stuffing pawprints leads from the wrecked cushion to her paws and
a tuft of stuffing clings to the tip of her tail.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    src = os.path.join(HERE, "entry.png")
    size = os.path.getsize(src)
    assert 0 < size <= 1_048_576, f"entry.png must be <= 1 MiB, got {size}"
    with open(src, "rb") as fh:
        header = fh.read(24)
    assert header[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    assert (width, height) == (1024, 1024), f"expected 1024x1024, got {width}x{height}"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    print(f"wrote /output/entry.png ({width}x{height}, {size} bytes)")


if __name__ == "__main__":
    main()
