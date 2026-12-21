"""Write a short inspired-by perfume recipe to /output/entry.txt."""

import os

RECIPE = """Good Girl-inspired perfume (20.00 g spray, 15% scent)
Use cosmetic-grade oils/absolutes only; obey supplier IFRA skin limits if lower.
Tuberose 0.70 g; jasmine sambac 0.60 g; coffee 0.35 g; cacao 0.30 g; almond 0.35 g; tonka bean 0.35 g; vanilla 0.35 g; perfumer's alcohol 17.00 g. Total 20.00 g.
Floral heart leads; coffee-cacao warms the middle; almond-tonka-vanilla sweetens the base.
1) Tare a clean glass bottle on a 0.01 g scale. Fresh pipette each: add vanilla, tonka bean, almond, cacao, then coffee; swirl.
2) Add tuberose and jasmine sambac last so bright flowers stay clear; swirl.
3) Pour in alcohol slowly, cap, shake 30 seconds, label date/ingredients.
4) Macerate/cure cool and dark at least 14 days (21 smoother), shaking gently daily in week 1.
Safety: patch-test one drop on inner elbow; wait 24-48 hours. Stop/wash off if redness, itch or burning. Never ingest, spray eyes, or use on broken/irritated skin. Keep from flame/children.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
