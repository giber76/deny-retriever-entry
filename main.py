#!/usr/bin/env python3
"""Entry point: copy the rendered cartoon to /output/entry.png.

The picture itself is drawn deterministically by render.py (Pillow,
seeded, no fonts, no external assets) and shipped as entry.png, so the
grader run needs nothing but the standard library.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.png"), "/output/entry.png")


if __name__ == "__main__":
    main()
