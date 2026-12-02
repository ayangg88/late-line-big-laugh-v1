#!/usr/bin/env python3
"""Late Line, Big Laugh — one-line late-to-work excuse.

Writes a single short line to /output/entry.txt.
Deterministic: no network, no randomness, no clock.
"""
import os

LINE = "My smart lock updated overnight and now it doesn't recognise me either."


def validate_entry(line):
    """Check the line meets the sealed gate before writing it.

    The gate requires one UTF-8 line of 1-140 characters that is not
    whitespace-only. A bad line is a bug in this file, not something to
    silently write, so fail loudly instead of producing a bad entry.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a str")
    if not line.strip():
        raise ValueError("entry must not be whitespace-only")
    if not (1 <= len(line) <= 140):
        raise ValueError("entry must be 1-140 characters, got %d" % len(line))
    line.encode("utf-8")


def main():
    validate_entry(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
