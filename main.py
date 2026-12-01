#!/usr/bin/env python3
"""Last Words at 1 Percent — a make.fun entry.

Writes one line, the last words of a phone whose battery has hit 1%,
to the entry file. Deterministic: no network, no randomness, no input.
"""

import os
import sys

LINE = "Okay, confession: every battery percentage I ever showed you was a guess. Even this o—"


def main() -> int:
    if not LINE.strip() or not 1 <= len(LINE) <= 200 or "\n" in LINE or "\r" in LINE:
        print("error: entry line failed validation", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
