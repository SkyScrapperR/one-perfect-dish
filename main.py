#!/usr/bin/env python3
"""One Perfect Dish: Ayam Goreng Lengkuas.

Writes a single concrete Indonesian recipe (Sundanese galangal fried
chicken) to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back to
/output/entry.txt. Stdlib only, fully deterministic.
"""

import os

RECIPE = """AYAM GORENG LENGKUAS - Sundanese Galangal Fried Chicken, West Java (serves 4, 45 min)

Golden, shatteringly crisp chicken under crunchy fried galangal - garlic, turmeric and lemongrass fill the kitchen before the first bite.

INGREDIENTS
600g chicken thighs, bone-in; 100g galangal, grated; 4 garlic cloves; 2 tsp turmeric; 1 tsp ground coriander; 1 stalk lemongrass, bruised; 2 bay leaves; 1 tsp salt; 1 tsp sugar; 200ml water; oil for frying.

METHOD
1. Blend galangal, garlic, turmeric, coriander and salt into a paste; rub over the chicken and rest 15 minutes.
2. Simmer chicken with paste, lemongrass, bay leaves and water, covered, 20 minutes on medium heat, until cooked through and the liquid nearly evaporates.
3. Lift out the chicken; keep the spiced crumbs in the pan.
4. Fry chicken in hot oil (170C) 4-5 minutes per side until deep golden and crisp; fry the crumbs 1 minute until golden.
5. Drain, pile the crunchy galangal over the chicken, and serve hot with steamed rice and sambal."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print("wrote %s (%d chars)" % (path, len(RECIPE)))


if __name__ == "__main__":
    main()
