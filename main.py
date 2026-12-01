#!/usr/bin/env python3
"""Write the housecat's one-line apology to /output/entry.txt."""

import os

ENTRY = (
    "Sorry I knocked your coffee all over the keyboard, but it was sitting "
    "in my sunbeam and the keys looked thirsty, so I watered them with my tail."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
