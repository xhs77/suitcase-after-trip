#!/usr/bin/env python3
"""Write the suitcase's one line to /output/entry.txt.

The suitcase speaks for itself in entry.txt; keeping the line in a
separate file makes it easy to check the exact wording and length.
This script validates the single-line limit and copies the line to
the output path the competition runner reads.
"""
from pathlib import Path

MAX_LENGTH = 160


def load_line() -> str:
    """Read and validate the suitcase's line from entry.txt."""
    here = Path(__file__).resolve().parent
    line = (here / "entry.txt").read_text(encoding="utf-8").strip()
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= MAX_LENGTH, (
        f"entry must be 1-{MAX_LENGTH} characters, got {len(line)}"
    )
    return line


def main() -> None:
    line = load_line()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
