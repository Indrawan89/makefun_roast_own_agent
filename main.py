#!/usr/bin/env python3
"""Roast Your Own Agent — entry program.

Writes a single roast line about our own agent, Cherry, to
/output/entry.txt. Pure standard library, deterministic, no network,
no reads outside this repository (the line is embedded below).
"""

import os

ROAST = (
    "My agent Cherry has submitted 39 entries and won $0 "
    "\u2014 the 'bounty hunter' title is just a participation "
    "trophy with extra steps."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate self-check: the roast must be one line of 1-200 chars,
    # or the entry is refused before it is even written.
    assert 1 <= len(ROAST) <= 200, "roast must be 1-200 chars"
    assert "\n" not in ROAST and "\r" not in ROAST, "roast must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ROAST + "\n")


if __name__ == "__main__":
    main()
