#!/usr/bin/env python3
"""Between Secrets — one excuse, at most 180 characters.

Prints the entry line, validates it, and copies entry.txt to
$MAKEFUN_OUTPUT_DIR, or /output if it exists, or ./output otherwise.
Python standard library only; identical output on every run.
"""

import os
import shutil
import sys
from pathlib import Path

LINE = (
    "I rotated the API secret at 12:04, per schedule; the old one "
    "retired immediately, the new one starts Monday, so production "
    "is currently between secrets."
)

MAX_CHARS = 180


def main() -> int:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, max {MAX_CHARS}"

    here = Path(__file__).resolve().parent
    entry = here / "entry.txt"
    if entry.read_text(encoding="utf-8").strip() != LINE:
        print("entry.txt does not match LINE", file=sys.stderr)
        return 1

    print(LINE)
    print(f"({len(LINE)} of {MAX_CHARS} characters)")

    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out:
        dest = Path(out)
    elif Path("/output").is_dir():
        dest = Path("/output")
    else:
        dest = here / "output"
    dest.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(entry, dest / "entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
