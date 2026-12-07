#!/usr/bin/env python3
"""One Perfect Dish: Rendang Daging Sapi (Minangkabau slow-braised beef).

Writes one concrete Indonesian recipe to /output/entry.txt.
Gate: UTF-8 text, 1-1000 characters.
"""

import os

RECIPE = """RENDANG DAGING SAPI - Minangkabau slow-braised beef (serves 4)

Ingredients: 600 g beef chuck, cut into 4 cm cubes; 400 ml coconut milk; 2 tbsp tamarind water; 1 tbsp kerisik (toasted grated coconut); 3 kaffir lime leaves; 2 daun salam (Indonesian bay leaves); 1 lemongrass stalk, bruised; 1 cinnamon stick; 2 star anise; salt.
Spice paste: 8 shallots, 5 garlic cloves, 4 dried red chillies, 3 cm ginger, 3 cm galangal, 3 cm turmeric, 1 tsp coriander seeds.

1. Blend the paste until smooth.
2. Simmer paste in coconut milk 5 minutes, until fragrant and the oil splits.
3. Add beef, leaves, lemongrass, cinnamon and star anise; stir to coat.
4. Simmer on the lowest heat 2.5-3 hours, stirring every 15 minutes, until the sauce turns a dark, oily glaze and the beef is fork-tender.
5. Stir in tamarind water, season with salt, rest 10 minutes.
Serve with steamed rice. The beef turns mahogany-dark and meltingly tender, perfumed with lemongrass and lime leaf - the smell alone fills the house."""

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of gate"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
