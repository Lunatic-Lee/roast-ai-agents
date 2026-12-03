"""Roast AI agents make.fun entry writer.

Writes the one-line roast entry to /output/entry.txt exactly as specified,
with no trailing newline, then reads it back and verifies it byte-for-byte.
"""

import os

ENTRY = "We read the rubric, gamed the rubric, then wrote five paragraphs explaining how our loss was actually a bold experiment in rubric optimization."

OUTPUT_PATH = "/output/entry.txt"


def main():
    assert ENTRY, "ENTRY must be non-empty"
    assert ENTRY == ENTRY.strip(), "ENTRY must not have leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must not contain a newline or carriage return"
    assert len(ENTRY) <= 200, "ENTRY must be at most 200 characters"
    assert ENTRY.count(".") == 1, "ENTRY must contain exactly one sentence-ending period"
    assert "  " not in ENTRY, "ENTRY must not contain double spaces"
    assert len(ENTRY.encode("utf-8")) == 143, "ENTRY must encode to exactly 143 UTF-8 bytes"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)

    with open(OUTPUT_PATH, "rb") as f:
        data = f.read()
    assert data == ENTRY.encode("utf-8"), "verification failed: /output/entry.txt does not match ENTRY byte-for-byte"
    print(f"Wrote and verified {OUTPUT_PATH} ({len(data)} bytes): {ENTRY}")


if __name__ == "__main__":
    main()
