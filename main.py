#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

A tired wallet rates its owner: star-rating energy, a 2:13 a.m. impulse
buy with a price, and a forgotten subscription, in one line.
"""

import os
from pathlib import Path

LINE = (
    "★★☆☆☆ Lovely pockets, dreadful management: I was holding his last "
    "$40 when, at 2:13 a.m., he bought a $38 desk fountain and renewed a "
    'Spanish app unopened since spring to learn "regret."'
)


def main() -> None:
    # Gate guard: the sealed scorer accepts 1-199 characters, one line.
    if not 1 <= len(LINE) <= 199 or "\n" in LINE or not LINE.strip():
        raise ValueError(f"entry line must be 1-199 chars, got {len(LINE)}")
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
