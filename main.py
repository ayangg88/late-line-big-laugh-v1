#!/usr/bin/env python3
"""Late Line, Big Laugh — one-line late-to-work excuse.

Writes a single short line to /output/entry.txt.
Deterministic: no network, no randomness, no clock.
"""
import os

LINE = "My smart lock updated overnight and now it doesn't recognise me either."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
