#!/usr/bin/env python3
"""One-line pitch selling ice to a penguin (make.fun bounty entry)."""

import os

LINE = (
    "The free ice outside is frozen tap water with ambition — "
    "this is single-origin glacier, aged 10,000 years, "
    "and today it comes with an umbrella, "
    "because your igloo deserves better than the puddle."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
