#!/usr/bin/env python3
"""Midnight Salted-Caramel Crunch Toast.

Writes one short toast recipe to <output dir>/entry.txt and guards the
make.fun gate: the file must be UTF-8 text of 1 to 600 characters, not
only whitespace. The program verifies its own output by reading the
file back byte-for-byte, so a truncated or corrupted write can never
pass silently.

Usage:
    python3 main.py

The output directory honours MAKEFUN_OUTPUT_DIR when set and defaults
to /output (the grader's sandbox output directory). Standard library
only; the run is fully deterministic.
"""

import os
import sys

# The recipe: one slice of bread, four ordinary pantry ingredients
# (salted butter, brown sugar, honey, flaky sea salt). The twist is
# frying the bread *in* the caramel, so the sugar lacquers the crust
# instead of just sitting on top of it.
RECIPE = (
    "Midnight Salted-Caramel Crunch Toast\n"
    "\n"
    "One thick slice of white bread. Melt 1 tbsp salted butter with "
    "1 tbsp brown sugar and 1 tsp honey in a pan over medium heat "
    "until it bubbles into golden caramel. Lay the bread in - listen "
    "for the sizzle - and fry 2 minutes a side, until the crust turns "
    "shattering-crisp and amber and the kitchen smells like a bakery "
    "at 2 a.m. Lift it out, shower with a pinch of flaky sea salt, "
    "and eat it hot, standing at the counter, while the caramel is "
    "still crackling."
)

MIN_CHARS = 1
MAX_CHARS = 600


def gate_ok(text: str) -> bool:
    """True when *text* passes the sealed gate: 1-600 chars, not blank."""
    return bool(text.strip()) and MIN_CHARS <= len(text) <= MAX_CHARS


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = os.path.join(out_dir, "entry.txt")

    # Gate checks on the text before writing anything.
    if not gate_ok(RECIPE):
        print(
            "error: recipe is %d characters, must be %d-%d and non-blank"
            % (len(RECIPE), MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        return 1

    # Encoding to UTF-8 raises if the text somehow is not valid UTF-8.
    data = RECIPE.encode("utf-8")

    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(data)

    # Verify by reading the file back byte-for-byte and re-gating it.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != data:
        print("error: written file does not match the recipe", file=sys.stderr)
        return 1
    text = written.decode("utf-8")
    if text != RECIPE or not gate_ok(text):
        print("error: written file fails the gate on read-back", file=sys.stderr)
        return 1

    print("wrote %s (%d characters, gate OK)" % (out_path, len(RECIPE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
