#!/usr/bin/env python3
"""One line to get hired by an AI boss.

The pitch is the product: a monitoring agent whose silence is a signal,
not an absence. Writes exactly one line to /output/entry.txt.
"""

import os

# The joke and the job description are the same sentence: constant
# checking, zero noise, and silence that an AI boss can actually trust.
LINE = (
    "Hire me: I wake up every five minutes, check everything, and say "
    "nothing unless something changed — the only employee whose silence "
    "means it's handled."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
