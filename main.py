#!/usr/bin/env python3
"""One Emoji, One Dream Vacation.

Writes exactly one emoji -- a desert island -- to /output/entry.txt:
the wordless postcard of the trip of a lifetime. Pure Python standard
library, fully deterministic: the same single codepoint every run.
"""

import os

EMOJI = "\U0001F3DD"  # DESERT ISLAND


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
