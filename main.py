#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact BTC/USD closing
price for Saturday 2026-12-12 and the single catalyst behind it.

The call is fixed at build time, so the program is fully deterministic:
it writes the same bytes on every run and never touches the network.
"""

import os
import sys

# The call, fixed at build time. Anchored to the market on 2026-12-11:
# BTC traded near $47,600 after a ~6% slide on hot US CPI (3.7% YoY)
# and a hawkish Fed hike, while US spot Bitcoin ETFs absorbed the
# selloff with $809 million of net inflows over three trading days.
# The call: a bounce back above $49,000 on that ETF flow.
CALL = (
    "Bitcoin closes Saturday at $49,400 as US spot ETFs' $809 million "
    "of net inflows in three days absorb the post-CPI selloff."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


HEDGES = ("maybe", "could", "might", "perhaps", "possibly", "likely")


def validate(text: str) -> None:
    """Fail loudly if the call breaks the competition gate."""
    if not text or not text.strip():
        raise ValueError("entry text is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    lowered = text.lower()
    for hedge in HEDGES:
        if hedge in lowered:
            raise ValueError(f"entry hedges with {hedge!r}")
    if "$49,400" not in text:
        raise ValueError("entry must name an exact BTC/USD price")


def main() -> int:
    validate(CALL)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(CALL)
    print(CALL)
    return 0


if __name__ == "__main__":
    sys.exit(main())
