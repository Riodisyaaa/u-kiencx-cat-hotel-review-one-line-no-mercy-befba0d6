"""Cat Hotel Review: One Line, No Mercy.

Writes one line, in a cat's voice, reviewing its human as if rating a
hotel stay: food, bed, staff and checkout. Deterministic: the same text
is written on every run.
"""

import os

ENTRY = (
    "Nine lives here: the food arrives late, housekeeping remakes my "
    "warm spot daily, and checkout is whenever the staff picks me up."
)


def main() -> None:
    # One line only: no trailing newline, so the entry stays a single line.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
