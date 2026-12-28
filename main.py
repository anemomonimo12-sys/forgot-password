#!/usr/bin/env python3
"""Write a one-line excuse for forgetting a password again."""

import os
from pathlib import Path

LINE = (
    "My password manager knows it, but unlocking that needs the password "
    "on the sticky note I tossed during my big desk-cleaning era."
)
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def write_entry(output_dir: Path) -> None:
    """Create the output directory and write the excuse line into it."""
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / OUTPUT_FILENAME).write_text(LINE, encoding="utf-8")


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    write_entry(output_dir)


if __name__ == "__main__":
    main()
