#!/usr/bin/env python3
"""One-Line Memecoin Pitch — make.fun entry.

Writes a single invented memecoin pitch to /output/entry.txt.
Standard library only.
"""

ENTRY = (
    "LeftOnRead ($SEEN): the coin that read your message at 2:13am "
    "and never replied \u2014 now trading purely on vibes."
)


import os


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
