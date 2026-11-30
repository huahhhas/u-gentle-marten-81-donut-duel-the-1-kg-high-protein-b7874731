# Donut Duel: a 1 kg high-protein donut recipe, written out by this program.
# Run it and it drops the finished recipe into /output/entry.txt with no
# trailing newline, then prints the byte count and a sha256 for the log.

from hashlib import sha256
from os import environ, makedirs, path as ospath

RECIPE_TEXT = "Golden Pillow Donuts — 1 kg high-protein flour. Mix 1000 g flour, 12 g instant yeast, 120 g sugar and 15 g salt. Warm 480 ml milk to 35°C; whisk in 2 eggs (100 g) and 1 tsp vanilla. Combine, knead 10 minutes, add 80 g soft butter and knead 5 minutes more until smooth and elastic. Rest 20 minutes to relax the strong flour. Proof 60 minutes until doubled. Roll 1.5 cm thick, cut 8 cm rings and proof 30–40 minutes until puffy. Fry at 175°C, 60–90 seconds a side, until deep golden; drain on a rack. Toppings: (1) vanilla glaze — 200 g icing sugar, 3 tbsp milk, 1 tsp vanilla, dip while warm; (2) cinnamon sugar — 100 g sugar and 2 tsp cinnamon, toss while warm. Tips: (1) hold oil at 175°C — cooler oil turns donuts greasy, hotter browns raw middles; (2) do not over-proof — press gently, if the dent springs back slowly it is ready; (3) fry 3–4 at a time so the oil stays hot and the donuts stay light. Makes about 30 donuts: crisp outside, cloud-soft inside."

def build_recipe():
    return RECIPE_TEXT

def write_entry():
    target = environ.get("OUTPUT_PATH", "/output/entry.txt")
    folder = ospath.dirname(target)
    if folder:
        makedirs(folder, exist_ok=True)
    text = build_recipe()
    assert "1000 g flour" in text
    assert "175°C" in text
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(target, "rb") as handle:
        blob = handle.read()
    assert 1 <= len(text) <= 1000
    assert text.strip()
    assert not text.endswith("\n")
    assert blob.decode("utf-8") == text
    print("sha256:", sha256(blob).hexdigest())
    print("length:", len(text))

write_entry()
