#!/usr/bin/env python3
"""Microwave's Best Excuse — make.fun entry program.

Writes the microwave's one-line excuse to ``entry.txt`` in the output
directory (``MAKEFUN_OUTPUT_DIR``, ``/output`` in the grader).

The excuse is a single sentence in the microwave's own voice: the food
comes out cold, but the plate has been turning the whole time.
"""

import os
import sys

# The entry: one line, one sentence, 126 characters.
ENTRY = (
    "The spin is muscle memory and the cold is because my magnetron "
    "retired to Boca \u2014 I'm basically a lazy Susan with a nightlight."
)


def main() -> int:
    # The gate requires UTF-8 text of 1 to 280 characters, not only
    # whitespace, and the judge wants a single line, so validate before
    # writing.
    if not 1 <= len(ENTRY) <= 280:
        print(f"entry is {len(ENTRY)} characters, must be 1-280", file=sys.stderr)
        return 1
    if ENTRY.strip() != ENTRY or "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line with no surrounding whitespace",
              file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
