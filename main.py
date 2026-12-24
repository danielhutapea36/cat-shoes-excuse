#!/usr/bin/env python3
"""Cat-shoes excuse entry.

Writes one original one-line excuse for being late because the cat sat
on the entrant's shoes, to /output/entry.txt.

Stdlib only, fully deterministic: the same line every run, no randomness,
no network, no input files.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my cat sat on my shoes, stared me down, "
    "and I missed the meeting because you don't evict a warm cat mid-nap."
)


def main() -> None:
    text = EXCUSE.strip()
    if not text:
        raise SystemExit("excuse is empty")
    if len(text) > 159:
        raise SystemExit(f"excuse is {len(text)} chars, must be 1-159")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
