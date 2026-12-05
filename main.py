#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, falsifiable prediction about Bitcoin and AI in 2027
to /output/entry.txt, after self-checking the competition gate.
"""

import os

# A price, a date, and a share of volume: three numbers a reader in 2027
# can check and call wrong, so the line stakes something instead of hedging.
ENTRY = "Bitcoin closes above $250,000 on 30 June 2027, driven by AI trading agents executing over half of all exchange volume that day."

MAX_CHARS = 180


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be blank"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, over the 180-char gate"
    assert "\n" not in text, "entry must be a single line"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()
