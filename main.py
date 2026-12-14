#!/usr/bin/env python3
"""Entry for make.fun bounty: What Your Phone Battery Really Thinks of You Wins.

Writes one line to /output/entry.txt (or the path given as argv[1]).
Standard library only, fully deterministic: the same line every run.
"""

import os
import sys

# Draft 1 ran 28 words, over the 25-word cap, with two jokes stacked.
# Draft 2 (strangers folding laundry) left the battery a mere bystander.
# Final, 16 words: the battery itself was spent as a flashlight, hunting
# the charger its owner was sitting on all along. One recognisable
# moment, the weary verdict in the battery's own voice, and the
# punchline lands last, on "sitting on". No doomscrolling, no ignored
# charger, no dying-phone stock complaint.
ENTRY = (
    "You spent my last 3% as a flashlight, hunting for the charger "
    "you were sitting on."
)


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
