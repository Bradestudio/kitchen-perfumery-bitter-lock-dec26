#!/usr/bin/env python3
"""Kitchen perfumery: inspired-by Black Opium recipe, <=1000 chars."""
import os

RECIPE = """Black coffee absolute 0.90g leads this 10g, 25% batch: bitter first, sweet second.
Weigh into a dark bottle: black coffee absolute 0.90g, vanilla absolute 0.70g, jasmine absolute 0.25g, orange blossom absolute 0.20g, pear fragrance oil 0.15g, patchouli oil 0.12g, cedarwood oil 0.10g, pink pepper oil 0.08g, perfumer's alcohol 7.50g. Coffee+vanilla: 64% of the 2.50g concentrate; florals+pear 24%, patchouli+cedar 9%.
The trick is the bitter lock: stir coffee, patchouli and cedar into 2g of the alcohol first, rest 10 minutes, so the dark base sets before sweetness arrives. Add jasmine, orange blossom, pear, then vanilla and the last 5.50g alcohol. Pink pepper goes in last, in the final minute: its sparkle keeps coffee roasted and bitter, and stops vanilla making dessert.
Seal, shake 30 seconds, macerate 14 days dark at 18-22C, shaking 10 seconds daily; cure 7 more days. Patch-test 1 drop inside the elbow for 24 hours; stop if it itches or reddens, keep off broken skin, away from flame."""


def main():
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
