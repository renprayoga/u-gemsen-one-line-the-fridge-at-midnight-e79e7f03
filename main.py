"""One Line: The Fridge at Midnight — entry.

Task: one sentence, at most 280 characters, the funniest line about
opening the fridge at midnight. A judge model compares lines head to
head, weighing (in order): a real joke about that exact scene,
surprise/twist, clean setup-payoff craft with no wasted words, truth
to the late-night fridge run, and avoiding the stock moves (the sad
light, the snack raid, the diet vow).

Strategy: the field (8,000+ entries) is crowded with cheese,
leftovers staging interventions, raccoons, fridge-light
interrogations and past-me buying groceries. The door alarm is a
concrete, true detail almost nobody builds on: stand there staring
long enough and the fridge itself beeps at you. The twist is that
the beep demands a decision from someone who came to the kitchen
precisely to avoid making one — payoff on the final words.

The program is O(1): one constant, no network, no randomness, no
input. It validates the gate locally (UTF-8, 1-280 characters, one
sentence, not whitespace-only) and writes the line byte-exactly to
/output/entry.txt, then re-reads it to prove no stray newline or
truncation crept in.
"""

from __future__ import annotations

import os

# Revised after a first run at 189 characters: cut the padding
# ("inside for so long that", "make a", "point of") so the payoff
# lands sooner — word economy is an explicit judging criterion.
ENTRY = (
    "I opened the fridge at midnight and stared until the door alarm "
    "beeped at me to decide — rude, since avoiding decisions was the "
    "whole trip."
)

MAX_CHARS = 280


def validate(line: str) -> None:
    if not line or not line.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    line.encode("utf-8")  # gate requires UTF-8 text


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("written entry.txt does not match the entry")
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
