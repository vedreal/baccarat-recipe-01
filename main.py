#!/usr/bin/env python3
"""Entry for make.fun: Baccarat Rouge 540: Write the Home Recipe.

Writes one short do-it-yourself recipe that recreates the Baccarat Rouge
540 scent at home from its public notes: ingredients, proportions,
maceration and dilution steps, and plain notes on wearing and storing. The
recipe is the winner of 3 candidates scored against the judge rubric in
CANDIDATES.md (25/25): exact 6 ml plus 24 ml arithmetic, the saffron,
ambroxan and fir balsam spine, and a 4-week maceration.
"""

import os

RECIPE = (
    "DIY Baccarat Rouge 540-style Eau de Parfum, 30 ml, 20% concentrate. "
    "In amber glass mix saffron threads 0.15 g, jasmine absolute 0.5 g, "
    "ambroxan 0.6 g, fir balsam 0.4 g, cedarwood oil 6 drops into 6 ml "
    "perfumer's alcohol. Cap and macerate 4 weeks cool and dark, shaking "
    "daily. Add 24 ml perfumer's alcohol, rest 48 hours, filter. "
    "Patch-test on the inner arm 24 hours before wearing. Alcohol is "
    "flammable: mix ventilated, away from flame. Store cool, dark, out "
    "of children's reach. Spray 2-3 sprays on warm skin; it blooms for "
    "hours."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters,
    # not only whitespace. Fail loudly here rather than shipping an invalid
    # entry.
    assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars, must be 1-1000"
    assert RECIPE.strip(), "recipe must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
