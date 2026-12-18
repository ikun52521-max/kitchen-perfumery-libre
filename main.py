#!/usr/bin/env python3
"""Kitchen Perfumery: an original inspired-by Libre recipe for one small bottle.

Writes the recipe to /output/entry.txt (and prints it). Pure standard library.
"""

import os

ENTRY = """Libre, by way of the kitchen - an original inspired-by blend, not the proprietary formula. One 10.00 g bottle; 0.01 g scale.

Top: mandarin oil 0.25 g, blackcurrant bud absolute 0.05 g, petitgrain oil 0.15 g.
Heart: lavender oil 0.40 g, orange blossom absolute 0.20 g, jasmine absolute 0.15 g.
Base: white musk accord 0.20 g, vanilla absolute 0.10 g, cedarwood oil 0.15 g, ambergris accord 0.05 g.
Perfumer's alcohol 8.30 g. Total 10.00 g.

Method: weigh base, heart, then top notes into the bottle. Add the alcohol, cap, shake 30 seconds. Macerate in a dark cupboard 14 days, shaking daily the first week; rest 2 days. Bright lavender over a warm vanilla-musk base.

Patch test: dab a drop inside your elbow, wait 24 hours; do not wear it if skin itches or reddens."""

REQUIRED_NOTES = (
    "lavender", "mandarin", "blackcurrant", "petitgrain", "orange blossom",
    "jasmine", "musk", "vanilla", "cedar", "ambergris",
)


def validate(text):
    assert 1 <= len(text) <= 800, f"entry is {len(text)} characters, limit 800"
    assert text.strip(), "entry is only white space"
    lowered = text.lower()
    for note in REQUIRED_NOTES:
        assert note in lowered, f"missing note: {note}"
    assert "patch test" in lowered, "missing patch-test safety note"
    assert "macerate" in lowered, "missing maceration step"
    amounts = (0.25, 0.05, 0.15, 0.40, 0.20, 0.15, 0.20, 0.10, 0.15, 0.05, 8.30)
    assert abs(sum(amounts) - 10.00) < 0.001, "ingredient grams do not total 10.00 g"
    for amount in amounts:
        assert f"{amount:.2f} g" in text, f"amount {amount:.2f} g not in entry"


def main():
    validate(ENTRY)
    try:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
        os.chmod(path, 0o644)
    except OSError:
        pass  # Local run without /output: the printed text is the entry.
    print(ENTRY)


if __name__ == "__main__":
    main()
