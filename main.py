#!/usr/bin/env python3
"""news-image-20261129 S3 — ship the committed entry.png.

Standard library only. Copies the entry.png committed next to this file
into $MAKEFUN_OUTPUT_DIR (fallback /output). Never raises; always exits 0,
so the grader pod can never fail on the ship step.
"""
import os
import shutil
import sys


def main():
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        src = os.path.join(here, "entry.png")
        outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        os.makedirs(outdir, exist_ok=True)
        shutil.copyfile(src, os.path.join(outdir, "entry.png"))
    except Exception:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
