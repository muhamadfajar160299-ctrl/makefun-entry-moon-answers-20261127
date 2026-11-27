#!/usr/bin/env python3
"""Moon-answers entry: copy the one-line entry text to the output dir.

Stdlib only. The grader reads /output/entry.txt (or the directory
named by MAKEFUN_OUTPUT_DIR); this program just places the file there.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.txt")
    dst = os.path.join(out_dir, "entry.txt")
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != os.path.getsize(src):
        print("copy size mismatch", file=sys.stderr)
        return 1
    print(dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())

# Fallback output dir is /output when MAKEFUN_OUTPUT_DIR is unset.
