#!/usr/bin/env python3
"""Write the one-line excuse for 'It works on my machine' to /output/entry.txt."""

import os

LINE = (
    "It works on my machine \u2014 mine still has the API key I pasted in at 2am "
    "and never wrote down, and it died live in front of the client at 9am."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
