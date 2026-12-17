import os

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")

RECIPE = """Iced Matcha Latte (1 glass)

Ceremonial matcha 3 g, hot water 60 g, maple syrup 10 g, cold milk 150 g, ice 100 g.

1. Sift the matcha into a bowl, add the water and whisk in zigzags for 20 seconds until foamy.
2. Stir the syrup into the milk. Fill a glass with the ice, then pour in the milk.
3. Pour the matcha slowly over a spoon so it floats on top as a green layer. Stir before sipping.

Tip: use 80°C water, not boiling, which scorches matcha and turns it bitter.
"""


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE.strip())


if __name__ == "__main__":
    main()
