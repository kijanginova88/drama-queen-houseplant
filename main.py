#!/usr/bin/env python3
"""Drama Queen Houseplant.

Writes one short line — the most dramatic, funniest single line a houseplant
nobody has watered could say — to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
This line is 84 characters, in the plant's own voice.
"""

import os

ENTRY = "I asked for water. You gave me a podcast about self-care and a spray bottle of lies."

MAX_LEN = 140  # keep the line short: a single line, at most 140 characters


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be blank"
    assert 1 <= len(text) <= MAX_LEN, f"entry must be 1-{MAX_LEN} chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
