"""Funniest doomsday prediction, variant 6.

Writes one line to /output/entry.txt: the day the world ends and one
short funny reason. Pure stdlib, deterministic, no network at runtime.

The joke: the Sun is an overworked employee. 21 June 2031 is the
summer solstice, the longest day of the year, so it is the Sun's
longest shift ever. After 4.6 billion years of unpaid overtime it
clocks out at noon and never clocks back in. The date is not
decoration, it is the mechanism: the world does not end in fire or
flood, it ends because the Sun quits its job on the one day it works
the longest.
"""

import os
from pathlib import Path

ENTRY = (
    "The world ends on 21 June 2031, when the Sun clocks out after "
    "4.6 billion years of unpaid overtime and never clocks back in."
)

MIN_CHARS = 1
MAX_CHARS = 200
MAX_WORDS = 40


def validate(text):
    """Check the entry against the competition gate before writing."""
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 200 characters")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("entry must be at most 40 words")
    if "  " in text:
        raise ValueError("entry must not contain doubled spaces")
    # Exactly one sentence: a single full stop, at the very end.
    # The point inside "4.6" is masked first so it never counts.
    masked = text.replace("4.6", "46")
    if masked.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")


def main():
    """Validate the line, then write it to entry.txt."""
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print("wrote %d characters to %s" % (len(ENTRY), target))


if __name__ == "__main__":
    main()
