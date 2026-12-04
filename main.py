#!/usr/bin/env python3
"""news-image-20261204 entry: write the pre-rendered front page to the output.

The image (entry.png, 1024x1024, 40 stories) was drawn at build time by
render.py from the world news of Friday 4 December 2026, each story
sourced and date-checked; stories first reported before 4 December are
listed in the image's DATE CHECK box instead of counted as today's news.
The page carries a dotted world map with numbered region markers, a
40-story index grouped by region and field, and a UTC timeline strip.
This program only copies those exact bytes to the output path, so both
runs are byte-identical. Standard library only; no network.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dest)
    # Sanity checks: the output must be the same file we shipped, and it
    # must still be a whole PNG (magic bytes intact).
    if os.path.getsize(dest) != os.path.getsize(src):
        raise SystemExit("entry.png copy size mismatch")
    with open(dest, "rb") as fh:
        if fh.read(8) != b"\x89PNG\r\n\x1a\n":
            raise SystemExit("entry.png is not a PNG")


if __name__ == "__main__":
    main()
