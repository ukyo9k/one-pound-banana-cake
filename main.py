#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes the recipe text to /output/entry.txt. Python 3, stdlib only,
deterministic. Creates /output if missing; never deletes or recreates it.
"""

import os
import sys

RECIPE = """ONE-POUND BANANA CAKE
1 lb (454 g) each: plain flour, soft butter, caster sugar, eggs (~8), very ripe bananas (~4, peeled).

Heat oven to 180°C (350°F). Grease and line a 23 cm loaf tin; mash bananas smooth.
Cream butter and sugar 4-5 min until pale and fluffy; beat in eggs one at a time. Fold in banana, then flour in two batches, just until no dry streaks remain.
Spoon into tin, smooth top. Bake 55-65 min until deep golden; a skewer comes out clean. Cool in tin 10 min, then on a rack.
Result: moist, tender crumb, caramel-sweet aroma, flavour like the ripest banana, only better.

VARIATIONS
1. Walnut & cinnamon: fold in 100 g walnuts and 1 tsp cinnamon.
2. Chocolate swirl: swap 50 g flour for cocoa, marble in 100 g melted dark chocolate.

TIPS
- Moist crumb: stop the moment flour disappears; overmixing dries it out.
- Even rise: room-temperature butter and eggs, and don't open the oven for 30 min.
- Banana flavour: use black-flecked bananas; riper is stronger and sweeter."""

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 1000


def main() -> int:
    text = RECIPE
    if not text.strip():
        print("error: recipe is empty or whitespace-only", file=sys.stderr)
        return 1
    content = text + "\n"
    try:
        content.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"error: recipe is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    if not 1 <= len(content) <= MAX_CHARS:
        print(
            f"error: entry is {len(content)} chars, must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    print(f"wrote {OUTPUT_PATH} ({len(content)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
