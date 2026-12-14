#!/usr/bin/env python3
"""Spoon-Portrait Day: write the tiny-holiday entry to /output/entry.txt.

The holiday is composed from its three parts -- name, ritual, and the
closing flip -- then checked against the 140-character gate before
anything is written.
"""

import os
from pathlib import Path

NAME = "Spoon-Portrait Day"
RITUAL = "before lunch, grin into the back of a teaspoon"
FLIP = "The upside-down you has better hair — and is already smiling back."

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"
MAX_CHARS = 140


def compose() -> str:
    """Assemble name + ritual + flip into the one-line holiday."""
    return f"{NAME}: {RITUAL}. {FLIP}"


def main() -> None:
    text = compose()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(text + "\n", encoding="utf-8", newline="\n")
    os.chmod(OUTPUT_FILE, 0o644)


if __name__ == "__main__":
    main()
