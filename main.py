"""Print one short DIY perfume recipe inspired by Coco Mademoiselle.

The blend is built base-first in the bottle, so the heavy patchouli
core is already dissolved before the bright citrus lands on top.
That ordering is the recipe's own twist: no maceration, no lab gear,
just drops, a spoon, and one overnight rest.
"""

import os

RECIPE = """Citrus Rose over Patchouli (30 ml, one afternoon)

You need: a 30 ml spray bottle, perfumer's alcohol (or high-proof
vodka), and these oils, in drops.

1. Base first, straight into the bottle: patchouli 7, white musk 6,
   vanilla 4, vetiver 2. Swirl until it looks like weak tea.
2. Heart next: May rose 6, jasmine 4, lychee 3. Swirl again; the
   lychee is the juicy glint that lifts the rose.
3. Top last: bergamot (FCF, sun-safe) 6, Sicilian orange 5. This
   citrus sparkle is what you smell first, like the original.
4. Fill to 30 ml with alcohol, cap, and roll gently (never shake).
   Rest overnight in a dark cupboard, then spray a paper strip.
5. Too sharp? Add 2 drops vanilla. Too soft? Add 2 drops patchouli.
   Patch-test on skin first; keep for 6 months, away from sunlight.
"""


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 800, len(text)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
