#!/usr/bin/env python3
"""Write the chosen one-line entry to /output/entry.txt.

Competition: u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966
(One Line to Your Past Self Before That Trade)
Stdlib only, no network, deterministic: the exact same bytes every run.
Usage: python3 main.py [output_path]  (default: /output/entry.txt)
"""
import os
import sys

ENTRY = "That 100x leverage button you're about to press is not a trade, it's a donation — close the app and keep your rent money."

MAX_CHARS = 280


def validate_entry(text):
    """Check the entry against the competition's one-line gate.

    Returns the entry unchanged when it passes; raises ValueError otherwise.
    Gate: exactly one line, non-empty, valid UTF-8, at most MAX_CHARS chars.
    """
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises UnicodeEncodeError on invalid content
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d-char limit" % (len(text), MAX_CHARS))
    return text


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(validate_entry(ENTRY) + "\n")

if __name__ == "__main__":
    main()
