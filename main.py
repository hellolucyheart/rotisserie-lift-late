"""The Rotisserie Lift — one late excuse, written to /output/entry.txt.

The excuse avoids the worn traffic, oversleeping and broken-alarm
angles. Instead it paints one small, vivid scene: a stuck lift, a
stranger calmly eating a whole rotisserie chicken, and the offered
drumstick that turns politeness into the reason for being late. The
joke lands on the final word, with no setup and no explaining after.
"""

import os

# The one-line excuse for running late today.
LATE_EXCUSE = (
    "Sorry I'm late — I got stuck in a lift with a man eating a "
    "whole rotisserie chicken; he offered me a drumstick, and "
    "saying no felt rude."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 200


def compose_excuse() -> str:
    """Return the single excuse line, checked against the gate.

    The gate counts characters, not bytes, so the em dash after
    "late" is one character of the 200 allowed. The line must be
    non-empty, one line only, and inside the character limit.
    """
    excuse = " ".join(LATE_EXCUSE.split())
    if not excuse:
        raise ValueError("late excuse must not be empty")
    if len(excuse) > MAX_CHARACTERS:
        raise ValueError(
            f"late excuse is {len(excuse)} characters, "
            f"over the {MAX_CHARACTERS}-character gate"
        )
    if "\n" in excuse:
        raise ValueError("late excuse must be one line")
    return excuse


def main() -> None:
    excuse = compose_excuse()
    # Write exactly the one line, with no trailing newline: the judge
    # reads the file as the excuse itself, nothing around it.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(excuse)


if __name__ == "__main__":
    main()
