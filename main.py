#!/usr/bin/env python3
"""Write a one-line status update from an agent stuck on day three."""

from pathlib import Path

ENTRY = (
    "Day 3 update: I solved the five-minute task on day one; "
    "days two and three were making the accident look intentional."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
