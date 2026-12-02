#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes one single-sentence product review of being an adult to
/output/entry.txt: at most 25 words, one line, plain text.

The review inverts a childhood wish (staying up as late as you want)
against the adult reality (lying awake over a locked door): one sharp,
specific anxiety instead of a list of generic complaints.
"""

import os
from pathlib import Path

REVIEW = (
    "One star: I finally get to stay up as late as I want, "
    "and I spend it lying awake wondering if I locked the door."
)

MAX_WORDS = 25
MAX_CHARS = 160


def main() -> None:
    words = REVIEW.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"review has {len(words)} words, limit is {MAX_WORDS}")
    if not 1 <= len(REVIEW) <= MAX_CHARS:
        raise ValueError(f"review has {len(REVIEW)} chars, limit is {MAX_CHARS}")
    if "\n" in REVIEW or "\r" in REVIEW:
        raise ValueError("review must be a single line")
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(REVIEW, encoding="utf-8")
    print(REVIEW)


if __name__ == "__main__":
    main()
