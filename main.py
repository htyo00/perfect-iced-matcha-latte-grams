"""Write a short iced matcha latte recipe in grams to /output/entry.txt."""

import os

ENTRY = """Iced Matcha Latte (350g glass)
4g ceremonial matcha, 60g water, 180g cold milk, 12g honey, 100g ice.
1. Sift matcha into a bowl. Add honey and 60g water at 75°C.
2. Whisk in a fast W motion for 20 seconds, until smooth and lightly frothy, with no clumps.
3. Put ice in the glass, pour in milk, then slowly pour matcha over the ice so it layers green on white.
4. Stir and drink.
Tip: use 75°C water — hotter water makes ceremonial matcha bitter."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
