#!/usr/bin/env python3
"""make.fun entry: The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Writes one original funny line, in the router's own voice, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LINE = (
    "I dropped you because the neighbour's microwave seduced my 2.4GHz "
    "band, and honestly, I let it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
