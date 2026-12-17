#!/usr/bin/env python3
"""Grandma's Funniest One-Liner -- make.fun entry.

Writes one plain-text line, the funniest text a grandma would send,
to /output/entry.txt (the path the program/v1 harness gates on:
UTF-8 text of 1 to 120 characters).

The line is a fixed, hand-written sentence: deterministic by
construction, so two runs write the same bytes. Standard library
only, no network, no environment reads, and no dependence on the
working directory -- every path is resolved from this file's own
directory, except /output, which is the harness-provided output
mount.
"""

import os
from pathlib import Path

# The entry: all-caps grandma texting, a tech mishap, the mandatory
# you-look-thin, and a Sunday summons with Tupperware, in one line.
# Beat by beat: the caps say she thinks texting needs volume; the
# Spanish TV is a mishap she caused and cannot undo; "you look
# thin" arrives from nowhere, as it always does; and the Tupperware
# order implies leftovers are already packed with your name on them.
# Nothing explains the joke, because grandma never would.
LINE = (
    "HELLO DEAR, IT'S GRANDMA. I pressed something and the TV is "
    "Spanish now. You look thin. Come Sunday. Bring Tupperware."
)

MAX_CHARS = 120


def output_path() -> Path:
    """Where the judged text goes.

    The harness mounts /output for the entry's program. Locally,
    where that mount does not exist, write beside this script
    instead so the program can still be run and verified by hand.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    text = LINE
    if not text.strip():
        raise SystemExit("entry line is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry line must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry line is {len(text)} chars, cap is {MAX_CHARS}")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} chars -> {path})")


if __name__ == "__main__":
    main()
