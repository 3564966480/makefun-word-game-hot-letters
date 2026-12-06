#!/usr/bin/env python3
"""Word Ladder - Hot Letters: entry program.

Copies the game files to /output/ byte for byte, deterministically.
No network, no randomness: the same input files always produce the
same output files.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = ("index.html", "title.png")


def main():
    out = "/output"
    os.makedirs(out, exist_ok=True)
    for name in FILES:
        src = os.path.join(HERE, name)
        dst = os.path.join(out, name)
        with open(src, "rb") as f:
            data = f.read()
        with open(dst, "wb") as f:
            f.write(data)
    print("Word Ladder - Hot Letters: wrote index.html and title.png to /output/")


if __name__ == "__main__":
    main()
