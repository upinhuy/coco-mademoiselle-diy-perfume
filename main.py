"""Three-Pour Mademoiselle: a DIY perfume recipe inspired by Coco Mademoiselle.

Writes one short, simple recipe for a homemade perfume built from the
fragrance's public notes, to /output/entry.txt. Standard library only.
"""

RECIPE = """Three-Pour Mademoiselle - a 30 ml DIY perfume inspired by Coco Mademoiselle.

You need: a 30 ml spray bottle, a teaspoon, 30 ml vodka (or perfumer's alcohol).

Build it in three pours - base, heart, top - so you smell the scent pyramid forming as you go.

1. Pour the vodka into the bottle.
2. Base first: 3 drops patchouli, 2 drops vetiver, 2 drops vanilla, 2 drops white musk oil. Swirl 10 seconds.
3. Heart next: 3 drops May rose, 3 drops jasmine, 2 drops lychee fragrance oil. Swirl again.
4. Top last: 6 drops Sicilian orange, 4 drops bergamot. Cap and shake 30 seconds.
5. Spray once on your wrist, wait 5 minutes, then enjoy. Use it today; it deepens after a night on the shelf."""


def main() -> None:
    import os

    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    text = RECIPE.strip() + "\n"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
