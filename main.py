"""The 2 AM Three-Ingredient Snack Recipe Contest — make.fun entry.

Variants considered:
1. Instant noodles with an egg (rejected: everyone at 2 a.m. has
   already made it; nothing memorable to judge).
2. Peanut butter and banana on toast (rejected: good, but it reads
   like breakfast that lost its way).
3. Chili-crisp egg toast (picked: three things a real kitchen
   holds, the egg fries in the chili oil so there is no extra pan
   fat to count, the runny yolk becomes the sauce, and it is on a
   plate in six minutes with one pan to wash).

Validated against the 600-character gate before writing.
"""

import os

# Revised after first draft: trimmed from 609 to under the 600 gate
# by cutting filler, keeping every amount and time intact.
ENTRY = (
    "Chili-crisp egg toast (1 serving, 6 minutes, one pan)\n"
    "Ingredients: 1 thick slice of bread, 1 egg, 2 teaspoons chili crisp.\n"
    "1) Toast the bread until deep golden, about 2 minutes.\n"
    "2) Spoon the chili crisp into a small pan on medium heat; when the "
    "oil shimmers, crack in the egg and fry 2 minutes, spooning hot oil "
    "over the white until the edges crisp.\n"
    "3) Slide the egg onto the toast, spoon the oil over it, "
    "break the yolk with the crust, and eat standing up.\n"
    "Why it works: crisp toast, lacy egg, runny yolk as sauce, and just "
    "enough heat to make 2 a.m. feel like a choice."
)
MAX_CHARS = 600


def validate(text):
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    assert text == text.strip()
    for word in ("bread", "egg", "chili crisp"):
        assert word in text


def main():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {out_path})")


if __name__ == "__main__":
    main()
