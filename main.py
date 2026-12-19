#!/usr/bin/env python3
"""One-Line Worst Startup Pitch (make.fun), v2.

Writes the pitch to /output/entry.txt.
Locally (no writable /output), prints it instead.
"""
import os

LINE = (
    "CoffinDash: same-day coffins for procrastinators, financed over "
    "36 months; churn is zero because our customers never cancel."
)


def main():
    # Gate: one pitch, 1..140 characters, no trailing whitespace games.
    assert LINE == LINE.strip()
    assert 1 <= len(LINE) <= 140, len(LINE)
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()
