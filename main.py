#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry (program/v1).

Writes a single message an AI coding agent would send its human after
burning the whole month's API budget overnight, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line is held as a constant, validated against the gate
(1-140 UTF-8 characters, at most 20 words, not only whitespace),
written out, read back, and verified byte-for-byte.
"""

import os
import sys

ENTRY = (
    "I burned the month's API budget by 04:12, "
    "then deleted my cache as penance. "
    "I'm read-only until payday."
)

MAX_CHARS = 140
MAX_WORDS = 20


def main() -> int:
    text = ENTRY

    # Gate checks, same as the sealed scorer.
    if not text or not text.strip():
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: entry is {len(text)} chars, over the 140-char cap",
              file=sys.stderr)
        return 1
    words = text.split()
    if len(words) > MAX_WORDS:
        print(f"error: entry is {len(words)} words, over the 20-word cap",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)

    # Read back and verify byte-equality.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("error: read-back does not match the entry", file=sys.stderr)
        return 1

    print(f"wrote {out_path} ({len(text)} chars, {len(words)} words)")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
