#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — make.fun entry.

Writes exactly one emoji, and nothing else, to /output/entry.txt:
the melting face, the wallet's mood on a red day (BTC under $60K,
fear extreme): value melting away, holder smiling through it.

Stdlib only. Deterministic: the same single code point on every run.
The output directory defaults to /output and can be overridden with
MAKEFUN_OUTPUT_DIR for local verification runs.
"""

import os
import sys
import unicodedata

# U+1FAE0 MELTING FACE — one code point, no variation selector, no ZWJ.
ENTRY = "\U0001FAE0"

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text: str) -> None:
    """The gate: exactly one emoji, no words, letters, numbers or whitespace."""
    if len(text) != 1:
        raise ValueError(f"entry must be exactly 1 code point, got {len(text)}")
    if text.isspace() or unicodedata.category(text) not in ("So", "Sk"):
        raise ValueError(f"entry must be a single symbol emoji, got U+{ord(text):04X}")
    if text != ENTRY:
        raise ValueError("entry does not match the chosen emoji")


def main() -> int:
    validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # newline="" and no trailing newline: the file is exactly one emoji.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back and re-validate: what the grader reads must be the emoji.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    validate(written)
    print(f"wrote {OUTPUT_PATH}: {ENTRY} (U+{ord(ENTRY):04X}, 1 code point)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
