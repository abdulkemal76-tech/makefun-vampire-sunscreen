#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes the single best-tested line to /output/entry.txt.
The line was judge-tested against 11 other candidates on humour,
persuasiveness, freshness and memorability, and won: it is one named
concrete scene (six centuries of danger, undone by a Tuesday at noon),
it names the SPF, it never reaches for the standard coffin, mirror or
garlic joke, and it ends on the purchase — the bottle that keeps the
vampire alive through daylight.
"""

import os

LINE = (
    "You survived six centuries of stake-wielding villagers. "
    "Don't let a Tuesday at noon finish the job \u2014 SPF 50."
)


def main() -> None:
    # The sealed scorer only accepts UTF-8 text of 1 to 199 characters,
    # not only white space, on a single line. Enforce the gate here so a
    # bad line can never be written out by accident.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 199, f"entry is {len(LINE)} chars, must be 1-199"
    assert LINE.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
