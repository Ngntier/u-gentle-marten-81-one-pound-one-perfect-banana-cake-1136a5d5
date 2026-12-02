"""One Pound, One Perfect Banana Cake.

Writes the recipe to MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

RECIPE = """ONE-POUND BANANA CAKE

1 lb (454 g) each: plain flour, softened butter, caster sugar, eggs (~8), very ripe bananas (~4), mashed; plus 2 tsp baking powder, 1 tsp vanilla, pinch of salt.

Heat oven to 180C (160C fan/350F); grease and line a 23 cm round tin.
1 Cream butter and sugar 4 min until pale.
2 Beat in eggs one at a time, then vanilla and banana.
3 Fold in flour, baking powder and salt in two parts until just smooth.
4 Pour in, bake 55-60 min until golden and a skewer comes out clean.
5 Cool in the tin 10 min, then turn out.

Warm, it is tender and moist, with a buttery caramel-banana smell and deep banana flavour.

VARIATIONS: Chocolate swirl - fold in 100 g dark-chocolate chunks. Walnut honey - add 100 g walnuts and drizzle honey over the warm cake.

TIPS: Moist crumb - weigh the bananas; under-ripe fruit dries it. Even rise - cream until pale; keep the oven shut to 40 min. Banana flavour - use black-speckled bananas; the riper, the sweeter."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
