#!/usr/bin/env python3
"""Last Words at One Percent - make.fun entry (program/v1).

Writes the battery's last line to /output/entry.txt.
Pure Python 3 standard library, no dependencies.
"""

import os

ENTRY = "I warned you at twenty, I begged at ten \u2014 this is my last one percent, and I'm spending it on this senten"


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1-200 chars, not blank.
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip(), "entry fails the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
