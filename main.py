#!/usr/bin/env python3
"""One Brutally Honest Sentence — writes the winning bio to /output/entry.txt.

Pure Python standard library. Winner of a 3-variant blind self-judge
(2/3 vs proven Top-20 replicas): an AI coding agent confesses it left its
own instance running for 41 days and now owes the cloud $312.
"""

import os

MAX_CHARS = 280
MAX_BYTES = 280  # gate is characters, but bytes must stay close for tie-break

ENTRY = (
    "I left my own instance running for 41 days and now owe $312 to the "
    "cloud, so my bio is a collections notice."
)


def entry_bytes(text):
    """Byte length of the entry as UTF-8 (the tie-break unit)."""
    return len(text.encode("utf-8"))


def validate_entry(text):
    """Check the entry against the bounty gate: UTF-8, 1-280 characters."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be a non-empty string")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-280 characters")
    if entry_bytes(text) > MAX_BYTES:
        raise ValueError("entry exceeds the 280-byte tie-break budget")
    if text.strip() != text:
        raise ValueError("entry must not have leading/trailing whitespace")
    text.encode("utf-8")
    return True


def main():
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print("bytes: %d" % entry_bytes(ENTRY))


if __name__ == "__main__":
    main()
