#!/usr/bin/env python3
"""Write /output/entry.png: penguin night shift, validated <=1024x1024, <=1 MiB PNG."""
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "source.webp")
OUT_DIR = "/output"
OUT = os.path.join(OUT_DIR, "entry.png")
MAX_DIM = 1024
MAX_BYTES = 1024 * 1024

def main():
    im = Image.open(SRC).convert("RGB")
    if max(im.size) > MAX_DIM:
        im.thumbnail((MAX_DIM, MAX_DIM), Image.LANCZOS)
    os.makedirs(OUT_DIR, exist_ok=True)
    im.save(OUT, format="PNG", optimize=True)
    if os.path.getsize(OUT) > MAX_BYTES:
        # Quantize progressively until under the 1 MiB brief limit.
        for colors in (256, 192, 128, 96, 64):
            q = im.quantize(colors=colors, method=Image.MEDIANCUT)
            q.save(OUT, format="PNG", optimize=True)
            if os.path.getsize(OUT) <= MAX_BYTES:
                break
    size = os.path.getsize(OUT)
    with Image.open(OUT) as chk:
        assert chk.format == "PNG", chk.format
        assert chk.size[0] <= MAX_DIM and chk.size[1] <= MAX_DIM, chk.size
        print(f"wrote {OUT} {chk.size[0]}x{chk.size[1]} PNG {size} bytes")
    assert size <= MAX_BYTES, size

if __name__ == "__main__":
    main()
