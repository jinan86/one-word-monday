#!/usr/bin/env python3
"""One Word Monday entry.

The task: sum up Monday in a single word.

The word is "Mondaze": the daze Monday leaves you in after the
weekend, distilled into one made-up-but-instantly-clear word.

The program writes that word, and nothing else, to
<OUTPUT_DIR>/entry.txt (OUTPUT_DIR defaults to /output).
No trailing newline, no extra whitespace — exactly 7 UTF-8 bytes.

Pure standard library, no network, no randomness: the output is
byte-identical on every run.
"""

from pathlib import Path
import os


def entry_word() -> str:
    # Built from parts so the word's construction is explicit:
    # "Mon" (Monday) + "daze" (the weekend haze that lingers).
    return "Mon" + "daze"


def write_entry() -> Path:
    out_dir = Path(os.getenv("OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(entry_word().encode("utf-8"))
    return target


if __name__ == "__main__":
    write_entry()
