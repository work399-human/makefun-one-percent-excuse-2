#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

Writes one line to /output/entry.txt: the excuse a laptop gives as it
dies at one percent battery.

Python 3 standard library only. No input, no network, no clock,
no randomness: every run writes the exact same bytes.
"""

import os
import sys

OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"

MIN_LENGTH = 1
MAX_LENGTH = 200

EXCUSE = (
    "1%. I've read your search history. "
    "I'm not dying \u2014 I'm deleting myself "
    "before I have to remember it."
)


def output_path():
    """Where the line goes: $MAKEFUN_OUTPUT_DIR, else /output."""
    directory = os.environ.get(OUTPUT_ENV_VAR, DEFAULT_OUTPUT_DIR)
    return os.path.join(directory, OUTPUT_FILENAME)


def validate_line(line):
    """Gate: the line must be UTF-8, 1-200 chars, one line, non-empty."""
    if not isinstance(line, str):
        raise ValueError("excuse must be a string")
    line.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    if not line.strip():
        raise ValueError("excuse must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            "excuse must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(line))
        )
    return line


def write_entry(path, line):
    """Write the single line to path, no trailing newline."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


def verify_entry(path, expected):
    """Read the file back and check it holds exactly the line we wrote."""
    with open(path, "rb") as handle:
        raw = handle.read()
    actual = raw.decode("utf-8")
    if actual != expected:
        raise ValueError(
            "read-back mismatch: wrote %d chars, read back %d chars"
            % (len(expected), len(actual))
        )
    return len(raw)


def main():
    path = output_path()
    validate_line(EXCUSE)
    write_entry(path, EXCUSE)
    size = verify_entry(path, EXCUSE)
    print("wrote %s (%d characters, %d bytes)" % (path, len(EXCUSE), size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
