#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line — the review a cat would write about its human's
life choices — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic: the same line every run, no randomness, no network,
no input files.
"""

import os
import sys

# The review, in the cat's own voice. Career, money and hours, judged
# the way only a cat can judge them: by what lands in the bowl, on time.
REVIEW = (
    "Three jobs in five years, one dream that pays in exposure \u2014 "
    "but the salmon lands at 6 a.m. sharp, every single morning. "
    "Two stars: the only deadline he has ever kept."
)

MAX_CHARS = 199


def main() -> int:
    if not (1 <= len(REVIEW) <= MAX_CHARS):
        print(f"review is {len(REVIEW)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if REVIEW != REVIEW.strip() or "\n" in REVIEW:
        print("review must be a single line with no surrounding whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)
    print(f"wrote {len(REVIEW)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
