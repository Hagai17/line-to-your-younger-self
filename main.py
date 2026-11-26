#!/usr/bin/env python3
"""One Line to Your Younger Self — make.fun entry.

Writes the single line to /output/entry.txt and prints it.
"""

import os

LINE = (
    "The night you sleep in the car outside her building, drive home \u2014 she marries "
    "someone else anyway, and your back never forgives you for that seat."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
