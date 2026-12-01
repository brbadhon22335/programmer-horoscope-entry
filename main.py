#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope entry.

Writes a single horoscope line for a programmer to /output/entry.txt.
Gate: UTF-8 text, 1-159 characters, not only white space.
"""

import os

LINE = (
    "This week Venus aligns with your pull request: a senior reviewer "
    "will approve it without reading a single line, and you will feel nothing at all."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 159, f"line is {len(text)} chars, gate needs 1-159"
    assert text.strip(), "line must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
