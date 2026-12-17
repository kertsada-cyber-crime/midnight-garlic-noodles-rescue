#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards — Garlic Butter Soy Noodles.

Writes one recipe card to /output/entry.txt (600-950 characters):
ingredients with exact ratios, a step-by-step method and one pro tip.
Standard library only; deterministic output.
"""

import os

CARD = """MIDNIGHT GARLIC BUTTER SOY NOODLES
Serves 1 · 12 minutes

INGREDIENTS
- 1 pack instant noodles (seasoning packet discarded)
- 1 tbsp butter
- 2 garlic cloves, minced
- 1 tbsp soy sauce
- 1 tsp brown sugar
- 1 large egg, beaten
- Pinch of chilli flakes (optional)

METHOD
1. Boil the noodles 3 minutes. Scoop out 2 tbsp of the starchy cooking water and set aside.
2. Melt the butter over medium-low heat. Add the garlic; cook 30 seconds until fragrant, never browned.
3. Off the heat, stir in the soy sauce, brown sugar and reserved water until the sugar dissolves.
4. On low heat, toss the noodles 1 minute until every strand turns glossy.
5. Push the noodles aside, pour in the egg and scramble 1 minute until just set, then toss and serve.

PRO TIP
The starchy water is the trick: its starch binds butter and soy into a glossy sauce that clings to every strand. Skip it and the sauce slides off, leaving dry noodles.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(CARD)


if __name__ == "__main__":
    main()
