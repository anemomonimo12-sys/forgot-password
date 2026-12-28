#!/usr/bin/env python3
"""Write a one-line excuse for forgetting a password again."""

import os
from pathlib import Path

LINE = (
    "My password manager knows it, but unlocking that needs the password "
    "on the sticky note I tossed during my big desk-cleaning era."
)


def write_entry(output_dir: Path) -> None:
    """Create the output directory and write the excuse line into it."""
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(output_dir)


if __name__ == "__main__":
    main()
