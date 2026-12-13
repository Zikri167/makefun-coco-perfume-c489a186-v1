import os

RECIPE = """Pocket Five — 5 ml roller, inspired by Coco Mademoiselle (not a copy)
Remember 3-3-3: three layers, one small bottle, one afternoon. You need a 5 ml glass roller, fractionated coconut oil, and dropper bottles of each scent oil.
1) Half-fill the roller with coconut oil.
2) Base: 1 drop patchouli, 1 vetiver, 2 vanilla, 2 white musk fragrance oil.
3) Heart: 3 May rose, 2 jasmine, 2 lychee fragrance oil.
4) Top: 3 Sicilian orange, 3 bergamot (FCF).
5) Top up with coconut oil, cap, roll between palms until clear.
The tiny batch is the idea: finish it fresh in a fortnight instead of ageing a big bottle. Rest overnight, shake, wear next day on wrists and neck.
Patch-test first; keep in a bag or drawer away from sun."""


NOTES = ("Sicilian orange", "bergamot", "May rose", "jasmine", "lychee",
         "patchouli", "vetiver", "vanilla", "white musk")


def main():
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    assert RECIPE.strip()
    lowered = RECIPE.lower()
    missing = [note for note in NOTES if note.lower() not in lowered]
    assert not missing, missing
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
