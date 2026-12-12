#!/usr/bin/env python3
"""Write the one-line Wi-Fi excuse for the make.fun bounty to entry.txt.

Deterministic: always the same single line, no trailing newline, no
randomness, no network, no clock. Output dir: MAKEFUN_OUTPUT_DIR
(default /output).
"""

import os
from pathlib import Path

# Humanize pass (--creative --lang=en): dropped the "behind the TV"
# clause — a saturated placement detail in the live feed — so the
# confession is the single idea and the line reads as one spoken beat.
ENTRY = (
    "I dropped you because a website asked if I was a robot — "
    "six years of blinking, and I was tired of lying for both of us."
)


def output_path() -> Path:
    """Return the entry.txt path inside the configured output directory."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def main() -> None:
    output_path().write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
