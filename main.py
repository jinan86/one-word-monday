#!/usr/bin/env python3
"""One Word Monday — make.fun entry.

Writes a single word that sums up Monday to /output/entry.txt.

The word: "Mondaze" — Monday, still dazed from the weekend.
Pure Python standard library, no network, no dependencies,
fully deterministic: every run writes the same bytes.
"""

import os
import sys

WORD = "Mondaze"


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(WORD)
    return 0


if __name__ == "__main__":
    sys.exit(main())
