#!/usr/bin/env python3
"""Entry for the "Late Again: Funniest One-Line Excuse" bounty.

Writes a single line -- the funniest possible excuse for being late to
work, under 160 characters -- to entry.txt in the output directory given
by MAKEFUN_OUTPUT_DIR (default /output).

Standard library only. No network, no reads outside the repository, no
writes outside the output directory, so it runs cleanly as any user.
"""

import os
import sys

LINE = (
    "Sorry I'm late \u2014 the lift stalled between floors with a man "
    "rehearsing his wedding vows, and leaving mid-speech felt ruder "
    "than being late."
)

MAX_CHARS = 159


def main() -> int:
    line = LINE.strip()
    if not line:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry line must be a single line", file=sys.stderr)
        return 1
    if any(ord(c) < 32 or ord(c) == 127 for c in line):
        print("error: entry line contains control characters", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            "error: entry line is %d characters (max %d)"
            % (len(line), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
