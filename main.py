#!/usr/bin/env python3
"""Self-Incriminating Bug Lines: The Long Comedy Jam.

Writes one funny bug-report subject line (at most 200 characters) in
which the reporter is obviously the one at fault, to
/output/entry.txt.
"""

import os

LINE = (
    "Bug: the 'Are you sure?' prompt is broken — I confirmed twice "
    "and it did exactly what it warned me about"
)


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
