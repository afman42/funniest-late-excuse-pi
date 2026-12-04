#!/usr/bin/env python3
"""makefun entry program for: Funniest Late Excuse: One Sentence, Judged.

Writes a single text sentence (the chosen excuse) to entry.txt in the
output directory. Deterministic, standard-library only.
"""

import os

OUTPUT_TEXT = (
    "My cat took the meeting sign, so I ran to the bakery hoping it would hand it back."
)


def self_check(text):
    # Character count must be within the hard gate (1..199).
    assert 1 <= len(text) <= 199, f"character count out of range: {len(text)}"
    # Not only whitespace.
    assert text.strip() != "", "text is only whitespace"
    # No newline characters, and exactly one terminal period at the very end,
    # with no other period in the text (no abbreviations with periods).
    assert "\n" not in text, "text contains a newline"
    assert text.endswith("."), "text must end with exactly one period"
    assert text.count(".") == 1, "text must contain exactly one period"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    self_check(OUTPUT_TEXT)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(OUTPUT_TEXT)


if __name__ == "__main__":
    main()
