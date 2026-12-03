#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Writes one line to /output/entry.txt: the funniest one-star review a
house cat would leave for its owner's work-from-home setup.

The review: the human types all day, feeds the cat late, and the
keyboard throne — warm, coveted, never actually the cat's — is the
final insult. 20 words, under the 130-character gate.
"""

import os

LINE = (
    "One star. The human types all day, feeds me late, and my keyboard "
    "throne is always warm but never mine."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        # The file is the review and nothing else: no trailing newline.
        f.write(LINE)


if __name__ == "__main__":
    main()
