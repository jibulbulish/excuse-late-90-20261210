#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late (quiet-lynx-90).

Writes a single original excuse, one line, to /output/entry.txt.
Python standard library only. Deterministic: no network, no randomness,
no files read outside this repository.
"""

import os

EXCUSE = (
    "A goose moved into my driveway at 7 a.m. this morning and started "
    "hissing at me in what I can only describe as cursive, so I let it win."
)


def main() -> None:
    assert "\n" not in EXCUSE, "excuse must be exactly one line"
    assert 1 <= len(EXCUSE) <= 200, "excuse must be 1-200 characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
