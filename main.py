#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Writes a single one-line horoscope for a programmer to /output/entry.txt:
a star-sign forecast (Libra) whose joke lands in the last few words, about
refactoring the one function nobody dares to touch.
"""

import os

LINE = (
    "Libra: you will finally refactor the function nobody dares touch, "
    "and discover the fear was its only documentation."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 159, f"line is {len(text)} chars, must be 1-159"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
