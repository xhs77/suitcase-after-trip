#!/usr/bin/env python3
"""Write the suitcase's one line to /output/entry.txt."""
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    line = (here / "entry.txt").read_text(encoding="utf-8").strip()
    assert 1 <= len(line) <= 160, "entry must be one line of at most 160 characters"
    assert "\n" not in line, "entry must be exactly one line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
