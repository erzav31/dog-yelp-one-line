#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — entry program.

Writes one short, funny Yelp review in a dog's voice to /output/entry.txt.
"""
import os

ENTRY = (
    "One star for the mailman: he rang the bell 47 times this week and "
    "never once delivered the package I could smell \u2014 it was me, and "
    "I'm not allowed to open myself."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
