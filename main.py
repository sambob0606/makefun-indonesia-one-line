#!/usr/bin/env python3
"""Indonesia in One Line entry.

Writes one vivid line promoting Indonesia to /output/entry.txt.
Standard library only, deterministic, exits 0.
"""

import os
import sys

# One concrete arc in a single day: stone temple at dawn, rich food at
# midday, clear sea at sunset. Specific places beat stacked adjectives,
# and the closing clause turns the picture into a return ticket.
LINE = (
    "Stand among Borobudur's stone bells at dawn, taste warm rendang in Padang "
    "by noon, swim in Gili Trawangan's clear water at sunset — Indonesia is one trip you will keep rebooking."
)


def main() -> int:
    text = LINE.strip()
    if not (1 <= len(text) <= 280):
        return 1
    if not text.strip():
        return 1
    output_path = "/output/entry.txt"
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
