#!/usr/bin/env python3
"""The Monday Morning Commit Message — make.fun bounty entry.

Writes a single-sentence git commit message explaining why production
broke on Monday morning to /output/entry.txt.

SPDX-License-Identifier: MIT
"""

import os

ENTRY = (
    "fix: prod broke Monday because Friday's deploy promoted staging "
    "to production and deleted production as staging"
)


def main() -> None:
    # One sentence, no trailing newline: the gate counts characters 1-200,
    # so the file holds exactly the commit message and nothing else.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
