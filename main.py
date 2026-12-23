#!/usr/bin/env python3
"""Write a one-line excuse for being late.

The saturated angles (traffic, alarm clock) are avoided. The derivative
pain is arriving on time and still being defeated by the building: the
lift stops on all 14 floors, and the measurable insult -- a man boarding
on floor 9 and pressing 10 -- is saved for the final words, where the
punchline lands. Every number can be true at once: in the building at
8:58, fourteen stops, boarding at 9, riding one floor to 10.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 I got here at 8:58, but the lift stopped on "
    "all 14 floors, and on floor 9 a man got in, looked at the buttons, "
    "and pressed 10."
)
MIN_CHARS = 1
MAX_CHARS = 160


def validate(text: str) -> str:
    """Return text unchanged if it passes the sealed gate, else raise."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry must not carry padding whitespace")
    # Brief checks, in the judge's order: a sayable excuse first, then
    # the fresh twist, kept crisp with the punchline last.
    lowered = text.lower()
    if not lowered.startswith("sorry i'm late"):
        raise ValueError("entry must read as an excuse said out loud")
    for required in ("8:58", "all 14 floors", "floor 9"):
        if required not in lowered:
            raise ValueError(f"entry lost a concrete detail: {required!r}")
    if not lowered.endswith("pressed 10."):
        raise ValueError("punchline must land in the final words")
    # Saturated angles deliberately kept out of this entry.
    for banned in ("traffic", "alarm", "snooze", "overslept"):
        if banned in lowered:
            raise ValueError(f"saturated angle crept back in: {banned!r}")
    # Arithmetic of the scene: boarding on 9 and pressing 10 is a
    # one-floor ride inside a 14-floor building, after an 8:58 arrival.
    boarded, pressed, floors = 9, 10, 14
    if not (1 <= boarded < pressed <= floors and pressed - boarded == 1):
        raise ValueError("floor numbers are inconsistent")
    return text


def output_path() -> str:
    """Honour OUTPUT_PATH for local tests; default to the grader path."""
    return os.environ.get("OUTPUT_PATH") or "/output/entry.txt"


def main() -> None:
    text = validate(ENTRY)
    path = output_path()
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
