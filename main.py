#!/usr/bin/env python3
"""One Emoji, One Dream Vacation.

Writes exactly one emoji -- a desert island -- to /output/entry.txt:
the wordless postcard of the trip of a lifetime. Pure Python standard
library, fully deterministic: the same single codepoint every run.
"""

import os

EMOJI = "\U0001F3DD"  # DESERT ISLAND

# The sealed gate accepts UTF-8 text of 1 to 8 characters, not only
# whitespace. A single emoji with no trailing newline is the smallest
# possible valid entry (4 bytes) and wins any byte-size tie-break.
MAX_CHARS = 8


def _validate(text: str) -> None:
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    _validate(EMOJI)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    # Read back and verify exactly what the judge will see.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != EMOJI:
        raise ValueError(f"entry.txt mismatch: {written!r} != {EMOJI!r}")


if __name__ == "__main__":
    main()
