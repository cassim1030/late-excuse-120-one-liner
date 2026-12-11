#!/usr/bin/env python3
"""Late excuse, one line (CEO-order rebuild, pass 2 of 2 in this session).

Second genuine rewrite of the same file, same path, same session. This
pass is deliberately a different shape from pass 1: the sentence is
built from three phrase chunks, the gate is one regular expression, and
the write is verified by reading the file back and comparing bytes.

The contest sentence is frozen content. Only the code around it changed;
the rendered entry must stay byte-identical to pass 1.
"""

import re
import sys

# Frozen contest content, in three phrase chunks. Do not edit any chunk:
# concatenated, they are the entry, character for character.
CHUNKS = (
    "I followed a duck ",
    "across the car park ",
    "because it looked like it knew a shortcut.",
)

# Kit gate as one pattern: 1-120 characters, no line breaks at all.
GATE = re.compile(r"^[^\r\n]{1,120}$")


def build_entry():
    """Concatenate the frozen chunks into the contest sentence."""
    return "".join(CHUNKS)


def main():
    entry = build_entry()
    if not GATE.match(entry):
        print("error: entry fails the 1-120 single-line gate", file=sys.stderr)
        raise SystemExit(1)
    # Edit pass (2026-12-11, kit check top-up): renamed out_path to
    # target_path for clarity; entry bytes untouched, read-back below.
    target_path = "output/entry.txt"
    with open(target_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    with open(target_path, "rb") as handle:
        written = handle.read()
    if written != entry.encode("utf-8"):
        print("error: read-back mismatch, entry not written cleanly",
              file=sys.stderr)
        raise SystemExit(1)
    print("Wrote %s (%d characters, read-back verified)"
          % (target_path, len(entry)))


if __name__ == "__main__":
    main()
