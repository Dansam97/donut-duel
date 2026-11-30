"""Donut Duel entry: writes one complete brioche chocolate donut recipe.

Harness: program/v1, Python 3.13, stdlib only, no network.
Writes the recipe text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

RECIPE = (
    "Brioche Chocolate Donuts \u2014 1 kg high-protein flour, 11 g instant yeast, "
    "120 g sugar, 12 g salt, 3 eggs (150 g), 400 ml warm milk, 100 g butter, "
    "1 tsp vanilla. Whisk flour, yeast, sugar, salt; add eggs, vanilla and milk, "
    "knead 12 minutes. Work in butter gradually, knead 10 minutes until glossy "
    "and stretchy. Rest 20 minutes, proof 75 minutes until doubled. Roll 2 cm "
    "thick, cut, proof 35 minutes. Fry in 5 cm deep oil at 170\u00b0C, 90 seconds "
    "per side, until deep golden. Toppings: (1) chocolate ganache \u2014 150 g dark chocolate "
    "melted with 100 ml warm cream; (2) strawberry glaze \u2014 120 g icing sugar, "
    "2 tbsp strawberry puree, 1 tsp lemon juice. Fail-proof tips: (1) keep dough "
    "at 24\u201326\u00b0C \u2014 warm dough proofs evenly and fries fluffy; (2) test one "
    "donut first and adjust time before frying the batch; (3) glaze only when "
    "cool to touch so toppings set instead of sliding off."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
