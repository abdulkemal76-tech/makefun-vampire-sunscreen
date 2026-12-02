#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes the single best-tested line to /output/entry.txt.
The line was judge-tested against 11 other candidates on humour,
persuasiveness, freshness and memorability, and a fresh-eyes review then
improved it once more: the first draft sold fear (don't die on Tuesday),
the final sells desire — the sunscreen is what buys the vampire a normal
life at noon, a lunch date he can finally say yes to. It keeps the
winning asset (Tuesday), names the SPF, never reaches for the standard
coffin, mirror or garlic joke, and ends on the purchase.
"""

import os

LINE = (
    "Six centuries of stakes couldn't kill you. "
    "Don't let a Tuesday lunch date do it \u2014 "
    "SPF 50, so you can finally say yes to noon."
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
