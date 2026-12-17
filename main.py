#!/usr/bin/env python3
"""Umbrella excuse, at most 280 characters (kit gate).

Judge brief: one funny English line in the umbrella's own voice,
excusing why it vanished in the rain; sharp twist on first read;
concrete umbrella detail (broken ribs, puddles, taxis); quotable.

Candidates considered:
1. Eloping with a taxi driver who actually opens it -- romantic,
   but the vanishing happens after the rain, not during it.
2. Simply quitting the job -- the most predictable excuse here,
   with no umbrella-specific detail to make it stick.
3. Seeing the forecast, remembering two broken ribs earned in
   puddle sword-fights, and entering witness protection -- the
   excuse, the damage, and the disappearance all land in one line.
Option 3 wins: umbrella voice, concrete ribs, twist in the last words.
"""
import os
import sys

LINE = (
    "I didn't vanish: I saw rain in the forecast, remembered my two broken "
    "ribs from your puddle sword-fights, and entered witness protection."
)
MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE and LINE == LINE.strip()
    out = sys.argv[1] if len(sys.argv) > 1 else (
        "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    )
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
