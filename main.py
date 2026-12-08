#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry.

Writes the pitch — a single sentence, exactly 100 characters, no trailing
newline — to /output/entry.txt. Stdlib only; no arguments, no network.
"""

import os

ENTRY = "CrustFund settles who takes the last slice of pizza, so the table can finally move on with its life."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
