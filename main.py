#!/usr/bin/env python3
"""Write the one-line late excuse for the make.fun bounty."""

import os

LINE = (
    "I'm late because my houseplants unionized, and their fern negotiator "
    "demanded watering for everyone before I could leave."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    # The grader reads this file as another user, so keep it world-readable.
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE + "\n":
        raise RuntimeError("entry.txt does not match the intended line")


if __name__ == "__main__":
    main()
