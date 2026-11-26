#!/usr/bin/env python3
"""Entrypoint for the news-image-20261126 poster.

Writes a 1024x1024 PNG poster summing up the news of Thursday
26 November 2026. No network, no randomness, no timestamps:
running it twice produces a byte-identical file.
"""

import os
import sys

# The grader runs `python3 -P -s main.py`, which does NOT put this script's
# directory on sys.path, so a sibling import would fail with
# ModuleNotFoundError. Add it explicitly (no network, no side effects).
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from draw_poster import build_poster


def main(argv):
    if len(argv) > 1:
        target = argv[1]
    elif os.path.isdir("/output"):
        target = "/output/entry.png"
    else:
        target = "entry.png"
    build_poster(target)
    print("wrote " + target)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
