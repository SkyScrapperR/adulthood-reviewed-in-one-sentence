#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes one single-sentence product review of being an adult to
/output/entry.txt: at most 25 words, one line, plain text.
"""

import os
from pathlib import Path

REVIEW = (
    "Two stars: childhood's free trial never warned me "
    "the paid version charges rent, taxes, and lower-back pain every month."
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
