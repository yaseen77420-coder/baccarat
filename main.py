#!/usr/bin/env python3
"""Entry for "Baccarat Rouge 540: Write the Home Recipe".

Writes one short DIY recipe (at most 1000 characters) to /output/entry.txt:
an inspired-by home blend from the scent's public notes, with proportions,
blending order, dilution, maceration and wearing notes.
Standard library only, no network, reads nothing.
"""

import os

MAX_CHARS = 1000  # the sealed scorer's limit for this bounty

RECIPE = (
    "BR540 at Home — 10ml EDP (20% oils)\n\n"
    "Oils (perfume-grade, from a fragrance-oil supplier): saffron 4 drops, "
    "jasmine absolute 6, amberwood 8, ambergris accord 6, fir balsam 4, "
    "cedarwood 6, ambroxan 5, oakmoss absolute 2, sugar-cane accord 1.\n\n"
    "Method: add oils to a 10ml glass bottle in base-to-top order — "
    "oakmoss, cedar, fir balsam, ambroxan, amberwood, ambergris, jasmine, "
    "saffron, sugar cane. Swirl. Add 8ml perfumer's alcohol (or plain "
    "vodka), cap, shake 30 sec.\n\n"
    "Macerate: 4 weeks in a cool dark place, shaking every few days; the "
    "saffron-amber warmth deepens.\n\n"
    "Wear: 1-2 sprays on warm skin (wrists, neck). Store away from heat "
    "and light; lasts about a year."
)

assert RECIPE.strip(), "entry must not be only white space"
assert 1 <= len(RECIPE) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
