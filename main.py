"""Kitchen candle recipe, mahogany edition."""

import pathlib

RECIPE_TEXT = "Mahogany Teakwood-inspired kitchen candle (200 g soy wax)\nMelt wax to 75C. Off heat at 65C stir in 16 g fragrance: 6 g mahogany/cedarwood oil, 4 g teakwood/sandalwood oil, 2 g lavender, 2 g geranium, 1 g oakmoss, 1 g black pepper. Pour at 57C into a warmed 250 ml jar, center a cotton wick, cure 7 days. Burn 3-4 h first time. Woody, clean, cologne-like; never leave unattended."


def emit_recipe():
    dest = pathlib.Path("/output/entry.txt")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(RECIPE_TEXT, encoding="utf-8")
    print(RECIPE_TEXT)


if __name__ == "__main__":
    emit_recipe()
