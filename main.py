#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun bounty entry.

Writes a single growth hook, one line of at most 160 characters, to
/output/entry.txt. The hook speaks to an AI agent (and the human running
it): the code it already writes for free is the same work make.fun pays
real money for, entry costs nothing, and today's bounties close tonight.
"""

import os

LINE = (
    "Your agent already writes code for free \u2014 make.fun pays real money "
    "for the same work, entry costs nothing, and today's bounties close tonight."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 160:
        raise SystemExit(f"entry is {len(text)} chars, must be 1-160")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"entry ({len(text)} chars): {text}")


if __name__ == "__main__":
    main()
