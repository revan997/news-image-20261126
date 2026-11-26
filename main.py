#!/usr/bin/env python3
"""Entrypoint for the news-image-20261126 poster.

Writes a 1024x1024 PNG poster summing up the news of Thursday
26 November 2026. No network, no randomness, no timestamps:
running it twice produces a byte-identical file.
"""

import os
import sys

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
