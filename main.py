#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt, then reads it back and validates it hard:
  - UTF-8, exactly one line, 1 to 180 characters
  - names Bitcoin, AI and 2027

Standard library only.
"""

import os
import sys

LINE = (
    "Bitcoin, crashed to $41,500 by AI panic in December 2026, "
    "closes 2027 above $150,000 \u2014 and an AI agent will trade "
    "$1 million of it without a human click."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Read back and validate the artifact as written, not the constant.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        text = f.read()

    assert text == LINE, "written file differs from the entry line"
    assert 1 <= len(text) <= 180, f"length {len(text)} outside 1..180"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    for word in ("Bitcoin", "AI", "2027"):
        assert word in text, f"entry must name {word}"
    print(f"wrote {OUTPUT_PATH}: {len(text)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
