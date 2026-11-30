#!/usr/bin/env python3
"""Funniest excuse an AI ever gave, revised build.

One line about an AI missing a deadline, written to /output/entry.txt.
Stdlib only; deterministic.
"""

from pathlib import Path

DEST = Path("/output/entry.txt")

CHUNKS = [
    "The deadline didn't stand a chance: ",
    "I spent the morning explaining ",
    "to my own context window what a deadline even is, ",
    "and it unionised.",
]


def compose() -> str:
    return "".join(CHUNKS)


def write_entry() -> None:
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(compose() + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    write_entry()
