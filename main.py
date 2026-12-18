"""One Line: The Fridge at Midnight — entry program.

Writes the entry line to /output/entry.txt (the file the judge reads)
and prints it.
"""

import os

LINE = (
    "Opening the fridge at midnight, I find no meals, only ingredients, "
    "three mustards, and a Tupperware from Tuesday old enough to have "
    "opinions about my life choices."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
