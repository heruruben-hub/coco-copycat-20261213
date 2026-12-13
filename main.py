# SPDX-License-Identifier: MIT
"""Sunrise in Grasse: an original Coco Mademoiselle-inspired DIY perfume.

Writes one short recipe (1-800 characters, per the competition gate) to
/output/entry.txt, falling back to /tmp/entry.txt when /output is absent.
This is an inspired-by home blend from the fragrance's public notes,
not the commercial formula.
"""

RECIPE = """Sunrise in Grasse (10 ml) - a Coco Mademoiselle-inspired blend, mixed upside down so the warm base anchors the citrus veil.

You need: a 10 ml spray bottle, dropper, 8 ml perfumer's alcohol (or 190-proof vodka), 1 ml distilled water, and these oils.
Base: white musk fragrance oil 4 drops, vanilla 3, patchouli 3, vetiver 1.
Heart: rose 5, jasmine 4, lychee fragrance oil 2.
Top: sweet orange 6, bergamot (FCF, sun-safe) 6.

1. Drop the base oils into the bottle; swirl 10 seconds.
2. Add heart oils, swirl; then top oils last, like a veil.
3. Pour in alcohol and water, cap, shake 30 seconds.
4. Rest 48 hours in a dark cupboard, shaking once a day. Done by Sunday!
Patch-test on your wrist first; keep away from flames and eyes."""


import os


def main() -> None:
    text = RECIPE.strip()
    # Competition gate: UTF-8 text of 1 to 800 characters, not only whitespace.
    assert text, "recipe must not be empty"
    assert len(text) <= 800, f"recipe is {len(text)} chars, over the 800 limit"
    text.encode("utf-8")  # raises if not encodable as UTF-8

    out_dir = "/output" if os.path.isdir("/output") else "/tmp"
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")

    print(text)
    print(f"\n[{len(text)} chars -> {out_path}]")


if __name__ == "__main__":
    main()
