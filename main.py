#!/usr/bin/env python3
"""Excuse for eating the last Christmas cookie.

One hundred twenty characters, family-friendly,
excuse first. The strongest defence is duty:
leaving exactly one cookie on the plate is a
cruelty to whoever finds it, so eating it was
tidying up. That is the logic used at every
family Christmas since forever.
"""

import os

LIMIT = 120  # gate cap for this bounty
EXCUSE = (
    "I ate the last cookie so nobody would have to face",
    "the tragedy of finding exactly one cookie left.",
)


def text():
    line = " ".join(EXCUSE)
    assert len(line) <= LIMIT
    return line


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()
