#!/usr/bin/env python3
"""One Perfect Dish: Coto Makassar (South Sulawesi beef soup, peanut-thickened).

Writes one concrete Indonesian recipe to /output/entry.txt.
Gate: UTF-8 text, 1-1000 characters.
"""

import os

RECIPE = """COTO MAKASSAR - South Sulawesi beef soup, peanut-thickened, serves four

You need: 650 g beef shin, hacked into 3 cm chunks; 2 lemongrass stalks, bashed flat; 140 g roasted peanuts, crushed; three daun salam; a teaspoon of asam jawa; three tablespoons rice flour, 100 ml water; salt; a knob of galangal, sliced; 1200 ml water.
Pound together: 2 tsp ground ketumbar, 7 shallots, 1 tsp cumin, 5 garlic cloves, three candlenuts, white peppercorns, a thumb of fresh turmeric.

1. Pound the spice mix to a nubbly paste in a mortar.
2. Simmer the beef forty minutes in water until a spoon sinks in easily.
3. Fold the paste through, drop in lemongrass and galangal with daun salam, then simmer twenty minutes.
4. Whisk in ground peanuts and rice-flour water; bubble gently ten minutes till silky.
5. Brighten with tamarind, salt to your liking; fish out lemongrass.
Ladle over ketupat and rice, crisp shallots scattered on top, lime halves to squeeze. Nutty, lemony, smoky - spoon after spoon, gone."""

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of gate"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
