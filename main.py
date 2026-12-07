#!/usr/bin/env python3
"""GPS one-liner entry: writes exactly one joke line to /output/entry.txt.

The line is a single spoken line in the voice of a GPS unit talking to a
driver who is completely lost: calm, chirpy, and keeping score of the
driver's U-turns instead of admitting it has no idea where they are.
"""

import os

LINE = "That was your seventh U-turn. In 100 metres, turn left \u2014 I am keeping score, and you are winning."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The sealed gate only accepts 1-200 characters of non-whitespace text,
    # so refuse to write anything outside that window instead of failing
    # silently at grade time.
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry line is {len(text)} characters, outside the 1-200 gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
