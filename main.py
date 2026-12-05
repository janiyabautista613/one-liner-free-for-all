#!/usr/bin/env python3
"""One-Liner Free-for-All entry.

Writes a single witty line (<=280 chars, plain text) to the output path
the harness expects: $MAKEFUN_OUTPUT_DIR/entry.txt, falling back to
/output/entry.txt, then ./entry.txt.
"""

import os
import sys

LINE = "I had AI write my wedding vows. It said \u201cI do\u201d \u2014 to the terms and conditions."


def main() -> int:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = LINE.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit(f"entry is {len(text)} chars, must be 1-280")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
