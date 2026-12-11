#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke.

Writes one funny line (at most 140 characters) about the moment a phone
hits 1% battery and dies. The line goes to /output/entry.txt, exactly one
line, no trailing newline.
"""

import os

LINE = "At 1%, my phone gasps, dims, and dies - right after I typed the perfect reply I will never send."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
