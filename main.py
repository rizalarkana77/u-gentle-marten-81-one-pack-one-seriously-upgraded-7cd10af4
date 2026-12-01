#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — writes one upgraded instant-noodle
recipe to entry.txt.

Gate: UTF-8 text of 1 to 1000 characters, not only white space. The recipe
upgrades exactly one 80g pack: garlic browned in butter, the pack's own
seasoning bloomed in that butter with kecap manis and chilli, a 6-minute
jammy egg, shredded chicken, bok choy and tomato, finished with fried
shallots, spring onion and lime.
"""

import os

MIN_CHARS = 1
MAX_CHARS = 1000

RECIPE = """Garlic-Butter Kecap Bowl
Base: 1 pack instant noodles (80g) + seasoning/oil.
Broth boost: 1 tbsp butter, 2 garlic cloves minced, 1 tsp kecap manis, 1 tsp lime juice, 1/2 tsp chilli flakes, 1/2 tsp sesame oil, 400ml water.
Protein: 60g cooked chicken, shredded. Veg: 40g bok choy, 1 tomato (80g) wedged. Egg: 1. Toppings: 1 tbsp fried shallots, 1 spring onion, 1 lime wedge.
Cook: 1) 400ml water, high: egg 6 min; peel. 2) Same water, medium: noodles+bok choy 2m30s; tomato last 30s. 3) Low: butter+garlic 1 min till golden; add seasoning, oils, kecap, chilli 20s. 4) Drain, keep 60ml water; toss in garlic butter, high, 30s. 5) Bowl with chicken, veg, jammy egg, shallots, spring onion, lime.
Variations: A) Tuna: 50g canned tuna, double lime. B) Peanut: 1 tbsp peanut butter in kept water, no kecap.
Tips: 1) Noodles out 30s early; hot butter finishes — never soggy. 2) Lime off heat cuts butter+sesame fat; acid last = bright, not bitter. 3) 6-min egg: jammy, rich, not heavy. Serve at once."""


def write_entry(output_dir: str, text: str) -> str:
    """Write ``text`` to ``entry.txt`` in ``output_dir`` after the gate check.

    The character gate (1-1000 chars, not only white space) is enforced
    before writing so a malformed recipe fails loudly instead of silently
    producing an invalid entry.
    """
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return path


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_entry(output_dir, RECIPE)


if __name__ == "__main__":
    main()
