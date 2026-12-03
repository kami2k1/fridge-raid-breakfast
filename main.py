#!/usr/bin/env python3
"""Fridge Raid Breakfast entry.

Writes one complete recipe — a 10-minute, high-protein breakfast a student
can cook from a basic fridge — to /output/entry.txt, where the house judge
reads it. The text is fixed: the program is deterministic, uses no network,
and runs in well under a second.
"""

from pathlib import Path

RECIPE = """The Golden Fridge-Raid Scramble
10 minutes · 1 pan · Serves 1 · ~35 g protein

You need:
- 2 eggs
- 2 slices bread
- 100 g Greek yogurt
- 30 g cheddar, grated
- 80 g frozen spinach
- 1 tsp butter or oil, salt, pepper, chilli flakes

1. Melt the butter in a pan over medium heat. Add the spinach with a pinch of salt and cook 2 minutes until wilted.
2. Beat the eggs with salt and pepper, pour over the spinach and stir gently for 2 minutes until just set and creamy.
3. Sprinkle in the cheddar, fold once, and take off the heat.
4. Toast the bread in the same pan, 1 minute a side.
5. Pile the eggs on the toast, spoon the cool yogurt alongside, scatter chilli flakes. Eat straight away."""


def main() -> None:
    # Gate guard: the entry must be 1-1000 UTF-8 characters, not only
    # whitespace, or it is never judged. Fail loudly here, not on the server.
    assert 1 <= len(RECIPE) <= 1000 and RECIPE.strip(), "recipe breaks the gate"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
