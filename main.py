#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late.

Writes one original one-line excuse to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt).

The excuse is a fixed, hand-written line: the speaker was late because
rehearsing the excuse itself in the mirror kept getting funnier, so they
stayed for the encore. A meta twist — the excuse for being late is that
the excuse was too good to leave. No network, no randomness, stdlib
only, fully deterministic.
"""

import os
import sys

# The entry: one original one-line excuse, well under the 200-char gate.
ENTRY = (
    "Sorry I'm late \u2014 I was rehearsing this excuse in the mirror "
    "and it kept getting funnier, so I stayed for the encore."
)

MAX_CHARS = 200


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: entry is {len(text)} chars, over {MAX_CHARS}",
              file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 for ch in text):
        print("error: entry must not contain control characters",
              file=sys.stderr)
        return 1
    if "  " in text:
        print("error: entry must not contain double spaces", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
