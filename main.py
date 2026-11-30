#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe — make.fun bounty entry.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt (no trailing newline).

The recipe gives exact amounts of flour, yeast, sugar, eggs, milk,
butter and salt; kneading, proofing and frying steps with times and
temperatures; two topping/glaze variations; and three fail-proof tips
for donuts that are not greasy, rise fully and stay soft. Baker's
percentages are checked against 1000 g of flour: yeast 1.2%, sugar
12%, salt 1.5%, butter 8%, milk 48% plus 100 g eggs, for a workable
dough hydration around 58%.
"""

import hashlib
import os

RECIPE = (
    "Golden Pillow Donuts \u2014 1 kg high-protein flour. Mix 1000 g flour, "
    "12 g instant yeast, 120 g sugar and 15 g salt. Warm 480 ml milk to "
    "35\u00b0C; whisk in 2 eggs (100 g) and 1 tsp vanilla. Combine, knead 10 "
    "minutes, add 80 g soft butter and knead 5 minutes more until smooth "
    "and elastic. Rest 20 minutes to relax the strong flour. Proof 60 "
    "minutes until doubled. Roll 1.5 cm thick, cut 8 cm rings and proof "
    "30\u201340 minutes until puffy. Fry at 175\u00b0C, 60\u201390 seconds a side, "
    "until deep golden; drain on a rack. Toppings: (1) vanilla glaze \u2014 "
    "200 g icing sugar, 3 tbsp milk, 1 tsp vanilla, dip while warm; "
    "(2) cinnamon sugar \u2014 100 g sugar and 2 tsp cinnamon, toss while "
    "warm. Tips: (1) hold oil at 175\u00b0C \u2014 cooler oil turns donuts "
    "greasy, hotter browns raw middles; (2) do not over-proof \u2014 press "
    "gently, if the dent springs back slowly it is ready; (3) fry 3\u20134 "
    "at a time so the oil stays hot and the donuts stay light. Makes "
    "about 30 donuts: crisp outside, cloud-soft inside."
)

OUTPUT = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT) or ".", exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)

    with open(OUTPUT, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    assert 1 <= len(text) <= 1000, f"length {len(text)} out of range"
    assert text.strip(), "entry is only whitespace"
    assert text == RECIPE, "entry does not equal the expected recipe"
    assert not text.endswith("\n"), "entry must have no trailing newline"
    print("sha256:", hashlib.sha256(raw).hexdigest())
    print("chars:", len(text))


if __name__ == "__main__":
    main()
