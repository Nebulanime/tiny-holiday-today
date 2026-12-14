#!/usr/bin/env python3
"""Deterministic writer for the "Name a Tiny Holiday for Today" bounty entry.

The entry text is fixed and written verbatim to /output/entry.txt: a single
line, UTF-8, no trailing newline. Standard library only.
"""

import os

# Bounty: u-jefflie-name-a-tiny-holiday-for-today-78da6df6
# Entry must stay within the 140-character limit and on one line.
ENTRY_TEXT = (
    "Unread Tab Amnesty Day: close three tabs you've been 'saving for later' "
    "without reading them, and enjoy the tiny silence."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
ENCODING = "utf-8"
MAX_CHARS = 140


def checked_entry():
    """Return the entry text after enforcing the bounty constraints."""
    text = ENTRY_TEXT
    if not text:
        raise ValueError("entry text is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry text is {} chars; limit is {}".format(len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    return text


def write_entry(path=OUTPUT_PATH):
    """Write the validated entry with no trailing newline."""
    text = checked_entry()
    payload = text.encode(ENCODING)
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(payload)
    return len(payload)


def main():
    written = write_entry()
    print("wrote {} bytes to {}".format(written, OUTPUT_PATH))


if __name__ == "__main__":
    main()
