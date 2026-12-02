#!/usr/bin/env python3
"""Generate the entry text for the One-Pound Banana Cake bounty.

Writes the recipe to /output/entry.txt, validating it first so the
submitted file is always exactly the intended text.
"""

import argparse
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
- Banana flavour: use black-flecked bananas; riper is stronger and sweeter.
"""

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the recipe text is a sane, single entry document."""
    if not isinstance(text, str):
        raise ValueError("recipe must be a string")
    if not text.strip():
        raise ValueError("recipe is empty or whitespace-only")
    encoded = text.encode("utf-8")  # raises UnicodeEncodeError if not UTF-8
    if not 1 <= len(encoded) <= 1000:
        raise ValueError(
            "recipe must be 1-1000 bytes, got %d" % len(encoded)
        )
    if text != text.rstrip("\n") + "\n":
        raise ValueError("recipe must end with exactly one trailing newline")
    return encoded


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the banana cake entry.")
    parser.add_argument(
        "--out",
        default=OUTPUT_PATH,
        help="destination path (default: %(default)s)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate the recipe only, without writing any file",
    )
    args = parser.parse_args(argv)

    data = validate(RECIPE)
    if args.check:
        print("recipe OK: %d bytes, valid UTF-8, single trailing newline" % len(data))
        return 0
    out_dir = os.path.dirname(args.out)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(args.out, "wb") as fh:
        fh.write(data)
    print("wrote %d bytes to %s" % (len(data), args.out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
