#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the houseplant's one-line performance review of its caretaker
to /output/entry.txt: one line, no more than 199 characters, in the
plant's own voice, honest about the watering, the light and the neglect.
"""

import os

LINE = (
    "My human waters me once, vaguely, on a Tuesday, then drags me between "
    "three windows chasing the sun, and still asks why my leaves are "
    "filing a formal complaint."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
