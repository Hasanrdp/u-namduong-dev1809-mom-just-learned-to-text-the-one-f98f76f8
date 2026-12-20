#!/usr/bin/env python3
"""Mom Just Learned to Text: The One-Liner entry.

Writes the single chosen text message to /output/entry.txt.
The line leans on the effort of a first text (nine minutes,
one finger) and lands on a mom who has instantly mastered
the most dangerous feature of all: screenshots.
"""

import hashlib
import os

LINE = (
    "Nine minutes, one finger, zero regrets: your ex liked "
    "my photo, I took screenshots. Dinner Sunday. Love, Mom"
)

# Pinned after the first verified local run: if the line ever
# changes by a single character, this check fails loudly
# instead of silently shipping a different entry.
EXPECTED_BYTES = 108
EXPECTED_SHA256 = (
    "04d93cea4222eef86af9d4c6bd283afe440134702be8cbf6b6cb6731f5ea0d9b"
)


def main() -> None:
    data = LINE.encode("utf-8")
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert len(data) == EXPECTED_BYTES, len(data)
    digest = hashlib.sha256(data).hexdigest()
    assert digest == EXPECTED_SHA256, digest
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(data)
    print(LINE)


if __name__ == "__main__":
    main()
