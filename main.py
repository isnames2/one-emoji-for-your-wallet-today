#!/usr/bin/env python3
"""One emoji for your wallet today -- make.fun entry #293.

Writes exactly one emoji to /output/entry.txt: the low-battery sign,
because the wallet is drained to zero. Pure Python standard library,
no network, fully deterministic.
"""

import os
import unicodedata

EMOJI = "\U0001FAAB"  # LOW BATTERY -- the wallet is drained
OUTPUT_PATH = "/output/entry.txt"


def is_single_emoji(text: str) -> bool:
    """True only for exactly one emoji code point and nothing else.

    A single code point in the Symbol-other category, with no letters,
    digits, punctuation or whitespace anywhere in the text.
    """
    if len(text) != 1:
        return False
    ch = text[0]
    if ch.isspace() or ch.isalnum():
        return False
    return unicodedata.category(ch) == "So"


def validate(text: str) -> None:
    """The entry must be exactly one emoji and nothing else."""
    if not text:
        raise ValueError("entry is empty")
    if not 1 <= len(text) <= 280:
        raise ValueError("entry length out of range")
    if not is_single_emoji(text):
        raise ValueError("entry must be exactly one emoji character")


def main() -> None:
    validate(EMOJI)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    os.chmod(OUTPUT_PATH, 0o644)
    # Read back and re-validate: what lands on disk must be the emoji alone.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    validate(written)
    if written.encode("utf-8") != EMOJI.encode("utf-8"):
        raise ValueError("written bytes differ from the emoji")


if __name__ == "__main__":
    main()
