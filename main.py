#!/usr/bin/env python3
"""Write the fridge-light one-liner to the harness output path."""
# The light keeps the night shift; Biscuit keeps the blame.

import os

LINE = (
    "3:04 a.m. I watched you eat Maya's labelled lasagna whispering "
    "'she counts cheese, not corners'; Biscuit gets blamed at breakfast, "
    "as he has since the wedding."
)


def main() -> None:
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)


if __name__ == "__main__":
    main()
