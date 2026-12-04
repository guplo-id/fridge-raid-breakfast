"""Fridge Raid Breakfast entry: write the recipe to /output/entry.txt.

The recipe is a fixed text (the entry is the writing, not a computation), so
the program only writes it out. It is deterministic: the same bytes on every
run.
"""
import os

RECIPE = """Golden Oats & Eggs — the One-Pan Power Skillet (10 min, 1 serving)

Ingredients:
- 2 eggs
- 40 g rolled oats (about 4 tbsp)
- 100 g Greek yogurt (about 6 tbsp)
- 1 small handful frozen mixed veg (about 80 g)
- 1 slice bread
- 1 tsp oil or butter
- Pinch of salt, pepper and paprika

Steps:
1. Heat the oil in a pan over medium heat. Tip in the oats and toast for 1 minute until nutty.
2. Add the frozen veg and 3 tbsp water. Cover and cook for 2 minutes until the veg is soft and the oats are plump.
3. Beat the eggs with the yogurt, salt and pepper. Pour over the pan and stir gently for 1-2 minutes until just set.
4. Tear the bread over the top, sprinkle with paprika, and eat straight from the pan.

Protein: about 29 g per serving (eggs 12 g, yogurt 10 g, oats 5 g, bread 2 g). One pan, no washing-up pile, and it keeps you full until lunch.
"""

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
