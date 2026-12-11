#!/usr/bin/env python3
"""Write the fridge-at-3-a.m. entry image to the output directory.

The artwork ships in this repository as asset.png (1024x1024 PNG).
The program copies those exact bytes to entry.png in the output
directory named by MAKEFUN_OUTPUT_DIR, falling back to /output.
It never deletes the output directory itself.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "asset.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    with open(source, "rb") as src:
        header = src.read(8)
        if header != b"\x89PNG\r\n\x1a\n":
            raise SystemExit(f"asset is not a PNG: {source}")
        src.seek(0)
        with open(target, "wb") as dst:
            shutil.copyfileobj(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
