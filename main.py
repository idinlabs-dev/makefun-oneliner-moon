#!/usr/bin/env python3
"""The Moon Finally Answers Back — make.fun one-liner entry.

Writes exactly one line of text (the Moon's comeback) to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Python 3.13, stdlib only.
"""

import os
import sys

ENTRY = "You asked for a sign, so here it is: stop texting your ex at 2 a.m. \u2014 I can see the screen."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
