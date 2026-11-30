#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single-line defense of a weird food pairing to /output/entry.txt.
Standard library only. The entry is one tight sentence: it names the foods,
gives a concrete reason the pairing works (temperature + texture contrast),
and ends on a dare.
"""

import sys
from pathlib import Path

ENTRY = (
    "Vanilla ice cream with kimchi: the cold cream douses the chilli fire, "
    "the crunch argues with the silk, and one spoonful turns "
    "\u201cyou\u2019re joking\u201d into \u201cpass the jar.\u201d"
)

OUTPUT_PATH = Path("/output/entry.txt")

MIN_ENTRY_LENGTH = 1
MAX_ENTRY_LENGTH = 199


def main() -> int:
    text = ENTRY
    if not (MIN_ENTRY_LENGTH <= len(text) <= MAX_ENTRY_LENGTH):
        print(
            f"entry length {len(text)} out of range "
            f"{MIN_ENTRY_LENGTH}-{MAX_ENTRY_LENGTH}",
            file=sys.stderr,
        )
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    try:
        encoded = text.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"entry is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(encoded)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
