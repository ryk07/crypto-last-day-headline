#!/usr/bin/env python3
"""The Headline From Crypto's Last Day — make.fun entry (program/v1).

Writes one original newspaper headline to /output/entry.txt.
Stdlib only. Paths are absolute; nothing depends on the working directory.
"""

import os

HEADLINE = (
    "CRYPTO DEAD AT 17 \u2014 LAST WORDS WERE \u201cBUY THE DIP\u201d; "
    "IN LIEU OF FLOWERS, FAMILY ASKS FOR MORE CRYPTO"
)

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HEADLINE)

if __name__ == "__main__":
    main()
