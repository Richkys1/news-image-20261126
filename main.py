#!/usr/bin/env python3
"""Entry point for news-image-20261126.

Copies the finished front-page image held in this repository to the
output directory the grader provides (MAKEFUN_OUTPUT_DIR, default
/output). Standard library only, no network, deterministic: the bytes
written are the bytes of entry.png, every run.
"""
import os
import shutil
import sys


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    if not os.path.isfile(src):
        sys.exit("entry.png missing from repository")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    size = os.path.getsize(os.path.join(out_dir, "entry.png"))
    if size > 1048576:
        sys.exit("entry.png exceeds 1 MiB")


if __name__ == "__main__":
    main()
