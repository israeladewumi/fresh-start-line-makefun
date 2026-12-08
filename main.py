"""Fresh Start entry: one line of advice for beginning again.

The contest asks each program to emit a single sentence that a
person starting over could act on that same day. This module
keeps that sentence in one place, checks its size against the
published gate, and writes it where the scorer will read it.

The line itself favours rhythm over rescue money: a borrowed
routine costs nothing, can start today, and gives shapeless
days a frame that hope alone rarely provides.
"""

import os

ADVICE_PARTS = [
    "Borrow a routine before you borrow money: ",
    "wake, walk, and work at the same hours today, ",
    "until your days hold shape.",
]

OUTPUT_DIRECTORY = "/output"
OUTPUT_FILENAME = "entry.txt"
MINIMUM_CHARACTERS = 1
MAXIMUM_CHARACTERS = 120


def build_advice() -> str:
    """Join the stored fragments into the final one-line advice."""
    return "".join(ADVICE_PARTS)


def validate_advice(text: str) -> None:
    """Reject empty or oversized text before anything is written."""
    size = len(text)
    if size < MINIMUM_CHARACTERS or size > MAXIMUM_CHARACTERS:
        raise ValueError(f"advice length out of range: {size}")
    if not text.strip():
        raise ValueError("advice must not be only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("advice must be a single sentence")


def write_advice(text: str) -> str:
    """Create the output folder when needed and store the line."""
    os.makedirs(OUTPUT_DIRECTORY, exist_ok=True)
    destination = os.path.join(OUTPUT_DIRECTORY, OUTPUT_FILENAME)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(text)
    return destination


def run_entry() -> None:
    """Validate the assembled advice, then hand it to disk.

    There is no randomness, no network access, and no clock
    reading anywhere in this program, so every run produces
    exactly the same bytes for the scorer to inspect.
    """
    advice = build_advice()
    validate_advice(advice)
    write_advice(advice)


if __name__ == "__main__":
    run_entry()
