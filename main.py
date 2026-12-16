#!/usr/bin/env python3
"""Entry generator for the One-Liner Laughs bounty (v2).

Writes a single fixed one-liner to /output/entry.txt when possible,
otherwise to entry.txt in the current working directory.
Stdlib only, fully offline and deterministic.
"""

import os
import sys

# The selected one-liner, kept verbatim.
JOKE = "My dentist asked if I floss, and my gums immediately snitched on me."


def validate(text):
    """Ensure the entry is one clean line of 1-200 characters."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def write_entry(text):
    """Write text as UTF-8, preferring /output/entry.txt."""
    primary = os.path.join("/output", "entry.txt")
    try:
        os.makedirs("/output", exist_ok=True)
        with open(primary, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        return primary
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        with open(fallback, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        return fallback


def main():
    text = validate(JOKE)
    path = write_entry(text)
    print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
