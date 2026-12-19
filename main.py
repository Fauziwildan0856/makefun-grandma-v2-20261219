#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — "Hosting Christmas".

Premise: the read receipt is the contract. Grandma does not argue,
plead, or explain; she simply notes the exact minute her message was
read ("at 6:14, dear") and treats that silent tap as consent. The
warmth of "dear" carries the gentle mischief, and the consequence —
you are now hosting Christmas for the whole family — lands in the
final clause, where the paperwork of family life becomes the punchline.
"""

import os
import sys
from pathlib import Path

ENTRY = "You read my message at 6:14, dear, so I've told the family you're hosting Christmas."


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"

    data = ENTRY.encode("utf-8")
    entry_path.write_bytes(data)

    # Read back and verify: byte-identical, one line, 1-120 characters.
    written = entry_path.read_bytes()
    if written != data:
        print("error: entry.txt does not match ENTRY byte for byte", file=sys.stderr)
        return 1
    text = written.decode("utf-8")
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if text != text.strip():
        print("error: entry must not have leading or trailing whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 120:
        print(f"error: entry is {len(text)} characters, must be 1-120", file=sys.stderr)
        return 1

    print(f"wrote {entry_path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
