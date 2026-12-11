#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest — make.fun entry.

Writes one funny line about the moment a phone hits 1% and dies
(at most 140 characters) to /output/entry.txt. Deterministic:
the same line every run.
"""

import os

LINE = "My phone hit 1% and died mid-text, so my last words are 'omw' — and my charger is already writing my eulogy."

MAX_CHARS = 140


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars, limit {MAX_CHARS}"
    assert "\n" not in line, "line must be a single line"
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    os.chmod("/output", 0o755)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod("/output/entry.txt", 0o644)
    print(f"Wrote {len(line)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
