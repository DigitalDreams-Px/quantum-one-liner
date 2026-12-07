#!/usr/bin/env python3
"""Quantum One-Liner Sprint — make.fun entry.

Writes exactly one funny line, spoken by a quantum computer, to
/output/entry.txt. Stdlib only, deterministic, no network.
"""

import os

LINE = (
    "My quantum computer's self-test says it is simultaneously working "
    "perfectly and completely broken, and it asked me not to look until "
    "it decides — which is the most honest status report I have ever "
    "received."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
