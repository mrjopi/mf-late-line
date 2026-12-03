#!/usr/bin/env python3
"""Late Line, Big Laugh — one-line late-to-work excuse.

Writes the entry to /output/entry.txt (or $ENTRY_OUTPUT for local runs).
Gate: UTF-8 text, 1-140 characters, not only whitespace.
"""

import os

ENTRY = "The office door's face scanner rejected me three times. It says I've changed. HR agrees."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def verify() -> None:
    """Self-check gate: re-read the written file and confirm it is the
    entry, byte-identical, valid UTF-8, within the 1-140 char gate."""
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")  # raises on invalid UTF-8
    assert text == ENTRY, "entry.txt content differs from ENTRY"
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"


def main() -> None:
    text = ENTRY
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    verify()


if __name__ == "__main__":
    main()
