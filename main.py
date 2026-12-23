#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The elevator explains floor 6.5, in its own voice.

Eight excuses were drafted and scored on petty detail, elevator
voice and punchline; the winner below is a sharpened hybrid:
both direction buttons, six hammered close-door presses, one
sigh aimed at the machine -- and then the machine answers by
inventing a floor where everybody waits together.
"""

import os
from pathlib import Path

# Gate: entry.txt must hold 1..160 UTF-8 characters, one line.
CHAR_BUDGET = 160

# Built from beats so the petty sequence stays in order:
# setup (both buttons), escalation (six close-door presses),
# insult (the sigh), revenge (6.5), sting (shared waiting).
BEATS = (
    "He pressed up and down,",
    "hammered 'close door' six times,",
    "then sighed at me,",
    "so I stopped at 6.5:",
    "congratulations, now we are both waiting.",
)

EXCUSE = " ".join(BEATS)


def destination() -> Path:
    """entry.txt inside MAKEFUN_OUTPUT_DIR, else OUTPUT_DIR, else /output."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        chosen = os.environ.get(variable)
        if chosen:
            return Path(chosen) / "entry.txt"
    return Path("/output") / "entry.txt"


def assert_gate(text: str) -> str:
    """Refuse to ship anything the sealed scorer would call invalid."""
    if text != text.strip() or "\n" in text:
        raise ValueError("the excuse must be exactly one trimmed line")
    if not 1 <= len(text) <= CHAR_BUDGET:
        raise ValueError(f"{len(text)} chars is outside 1..{CHAR_BUDGET}")
    for anchor in ("up and down", "six times", "6.5", "both waiting"):
        if anchor not in text:
            raise ValueError(f"missing anchor: {anchor}")
    return text


def main() -> None:
    line = assert_gate(EXCUSE)
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    print(f"entry.txt written: {len(line)}/{CHAR_BUDGET} chars")


if __name__ == "__main__":
    main()
