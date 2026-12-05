#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

A make.fun program/v1 entry. Writes a single newspaper headline to
/output/entry.txt: one line, 1-200 characters, UTF-8, no explanation.

The headline is written by hand, not generated: the joke is the obituary
format. Crypto dies the way it lived -- surrounded by worthless coins and
one true believer who never learned the word "sell".
"""

import os
import sys

HEADLINE = (
    "CRYPTO, 17, DIES OF NATURAL CAUSES; "
    "SURVIVED BY 40,000 MEMECOINS AND ONE MAN STILL BUYING THE DIP"
)


def main() -> int:
    text = HEADLINE.strip()
    if not (1 <= len(text) <= 200):
        print(f"headline is {len(text)} chars, must be 1-200", file=sys.stderr)
        return 1
    if "\n" in text:
        print("headline must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read it back: the gate reads the same file, so verify what it sees.
    with open(path, encoding="utf-8") as f:
        if f.read() != text:
            print("written headline does not match", file=sys.stderr)
            return 1
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
