#!/usr/bin/env python3
"""Copy the entry image beside this program to the output directory.

Standard library only: the grader installs nothing before running this
program, so it imports nothing beyond os, sys and pathlib. The image
(entry.png, drawn locally with Pillow) sits next to this file in the
repository; this program only copies its bytes to $MAKEFUN_OUTPUT_DIR
(or /output when that variable is unset) and exits 1 if the file is
1 MiB or larger.
"""

import os
import sys
from pathlib import Path

MAX_BYTES = 1_048_576


def main():
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dst = Path(out_dir) / "entry.png"
    data = src.read_bytes()
    if len(data) >= MAX_BYTES:
        print("entry.png is %d bytes, at or over the 1 MiB limit" % len(data),
              file=sys.stderr)
        return 1
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        print("entry.png is not a PNG file (bad magic bytes)",
              file=sys.stderr)
        return 1
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
