#!/usr/bin/env python3
"""The One Percent Excuse (make.fun program/v1).

Writes one line -- the excuse a laptop gives as it dies at one
percent battery -- to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt).

Gate: UTF-8 text, 1-200 characters, a single line, not blank.
Pure stdlib, no input, no network, no clock, no randomness:
two runs write byte-identical entry.txt files.

Run: python3 main.py
"""

import os
import sys

# The line, revised in-session. The laptop reframes its death as
# a choice, not a failure: it has read the owner's search history
# and would rather delete itself than remember it. First person,
# one breath, and a fresh angle -- no charging cable, no
# save-your-work, no update gag. "Read" beats "seen": a laptop
# reads data. The em-dash turn ("not dying -- deleting myself")
# is the joke; everything after it is the payoff.
LINE = (
    "1%. I've read your search history. I'm not dying — I'm "
    "deleting myself before I have to remember it."
)


def output_dir() -> str:
    """Where the entry goes: the grader's output dir, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate_line(line: str) -> str:
    """Check the line against the gate; return it cleaned."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry line must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry line is {len(text)} chars, gate wants 1-200")
    return text


def main() -> int:
    text = validate_line(LINE)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    # Read it back: the file the grader scores must be exactly the
    # validated line, one trailing newline and nothing else.
    with open(target, "r", encoding="utf-8") as fh:
        if fh.read() != text + "\n":
            print("entry.txt round-trip mismatch", file=sys.stderr)
            return 1
    print(f"wrote {target} ({len(text)} chars)")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
