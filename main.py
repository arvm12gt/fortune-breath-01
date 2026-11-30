#!/usr/bin/env python3
"""Fortune in One Breath.

Writes the single entry line — one fortune-cookie sentence for a human
living in 2026 — to /output/entry.txt. The output is fully deterministic:
the same fixed string is written on every run, with no trailing newline,
so two runs produce byte-identical files.
"""

import os

FORTUNE = (
    "Your phone remembers everything except the life you lived "
    "while scrolling."
)

MAX_FORTUNE_CHARS = 80  # gate: entry must be 1 to 80 characters
MIN_FORTUNE_CHARS = 1

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    if not (MIN_FORTUNE_CHARS <= len(FORTUNE) <= MAX_FORTUNE_CHARS):
        raise ValueError(
            f"fortune is {len(FORTUNE)} characters, outside the "
            f"{MIN_FORTUNE_CHARS}-{MAX_FORTUNE_CHARS} character gate"
        )
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w",
              encoding="utf-8", newline="") as f:
        f.write(FORTUNE)


if __name__ == "__main__":
    main()
