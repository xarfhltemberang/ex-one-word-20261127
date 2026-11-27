#!/usr/bin/env python3
"""One Word From Your Ex — entry program.

Writes exactly one word to /output/entry.txt (or $OUTPUT_PATH):
the word my ex would use to describe me.
"""

import os

ENTRY_WORD = "unavailable"


def main() -> None:
    word = ENTRY_WORD
    # Gate: 1-24 characters, exactly one word (no whitespace, non-blank).
    assert isinstance(word, str) and 1 <= len(word) <= 24, "word must be 1-24 characters"
    assert word.strip() == word and not word.isspace(), "word must not be blank or padded"
    assert not any(ch.isspace() for ch in word), "word must contain no whitespace"

    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(word)  # no trailing newline


if __name__ == "__main__":
    main()
