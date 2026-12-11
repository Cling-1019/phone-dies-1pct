#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke.

Writes one funny line (at most 140 characters) about the moment a phone
hits 1% battery and dies. The line goes to /output/entry.txt, exactly one
line, no trailing newline.
"""

import os

LINE = "At 1%, my phone gasps, dims, and dies - right after I typed the perfect reply I will never send."

# Gate guard: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
# exactly one line, not only whitespace. Fail loudly instead of shipping
# an invalid entry.
if not (1 <= len(LINE) <= 140) or "\n" in LINE or not LINE.strip():
    raise ValueError("entry line violates the 140-character gate")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
