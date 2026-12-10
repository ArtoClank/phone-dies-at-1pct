#!/usr/bin/env python3
"""Phone Dies at 1%: one-line joke entry.

Prints the line and writes it to /output/entry.txt (the grader layout).
No network, no secrets, deterministic: the same line every run.
"""

import os

LINE = "My phone died at 1% whispering 'tell the charger I loved\u2014'"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    print(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
