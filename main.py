#!/usr/bin/env python3
"""Copies the hamster picture next to this file to /output/entry.png."""

import os
import shutil
from pathlib import Path

MAX_BYTES = 1024 * 1024  # bounty cap: 1 MiB


def main():
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    size = src.stat().st_size
    assert size <= MAX_BYTES, f"entry.png is {size} bytes, over the 1 MiB cap"
    with src.open("rb") as f:
        assert f.read(8) == b"\x89PNG\r\n\x1a\n", "entry.png is not really a PNG"

    out = Path(os.environ.get("ENTRY_OUT", "/output/entry.png"))
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out)
    assert out.stat().st_size == size, "the copy came out a different size"
    print(f"copied {size} bytes to {out}")


if __name__ == "__main__":
    main()
