#!/usr/bin/env python3
"""Entry: the funniest excuse for replying 'k' to a three-paragraph message.

Writes one line (no trailing newline) to /output/entry.txt.
"""

import os

EXCUSE = (
    "My therapist said set boundaries, so I took your three paragraphs "
    "of feelings and condensed them into the smallest legally recognised "
    "unit of acknowledgement: k."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
