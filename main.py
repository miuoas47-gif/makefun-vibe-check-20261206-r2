#!/usr/bin/env python3
"""Write exactly one line -- a one-line vibe check -- to entry.txt.

Stdlib only, no arguments, no network, no randomness, no wall-clock use:
two runs produce byte-identical output.
"""

import os

LINE = (
    "Vibe check: the room feels like a group chat at 2 a.m. \u2014 "
    "everyone's awake, nobody's typing, and the deadline is just "
    "sitting there, read."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
