#!/usr/bin/env python3
"""make.fun bounty entry: Build a Word Game People Want to Play.

Deterministic, no network, no randomness, no timestamps.
Copies the self-contained game (index.html) and its title art
(title.png) from this repo's root to /output/, byte for byte.
Open /output/index.html in any browser to play — no server,
no network needed.
"""
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path("/output")
FILES = ["index.html", "title.png"]


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for name in FILES:
        shutil.copyfile(HERE / name, OUT / name)


if __name__ == "__main__":
    main()
