"""One short excuse for sleeping through an alarm."""

import os

LINE = (
    "I heard it, worked it into a dream about a fire drill, "
    "and evacuated straight back into sleep."
)
MAX_CHARS = 140


def checked_line():
    """Return the entry line after checking the gate's rules locally."""
    line = " ".join(LINE.split())
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("the entry must fit the character cap")
    return line


def main():
    line = checked_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
