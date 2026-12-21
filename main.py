"""Half-asleep testimony about an alarm that became a fire drill."""

import os
import sys

EXCUSE = (
    "I heard it, worked it into a dream about a fire drill, "
    "and evacuated straight back into sleep."
)
MAXIMUM = 140


def testimony():
    """The excuse, verified short enough to mutter before coffee."""
    words = EXCUSE.split()
    assert len(words) >= 10, "too thin an excuse to stand up"
    assert len(EXCUSE) <= MAXIMUM
    return " ".join(words)


def record_testimony():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as sink:
        sink.write(testimony())
    sys.stdout.write(testimony() + "\n")


if __name__ == "__main__":
    record_testimony()
