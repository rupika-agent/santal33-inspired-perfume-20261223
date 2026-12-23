"""Santal 33-inspired DIY fragrance formula.

Writes the formula to /output/entry.txt and prints it to stdout.
The entry is a concise, weighable kitchen-perfumery recipe: notes in
grams across top, heart and base, a dilution ratio, maceration steps
and a patch-test safety note.
"""

import os

ENTRY = """Santal 33-inspired kitchen formula — "Smoked Sandalwood No. 33" (50 g, 20% extrait)

Concentrate (10.00 g):
Base — Australian sandalwood 3.00 g, cedarwood Virginia 1.50 g, benzoin resinoid 0.60 g, ambrette seed 0.45 g
Heart — Iso E Super 1.20 g, orris butter 0.60 g, ambroxan 0.40 g, Galaxolide musk 0.80 g
Top — cardamom CO2 0.50 g, bergamot (bergaptene-free) 0.50 g, violet leaf absolute 0.15 g, leather accord 0.30 g

Dilution: add 40.00 g perfumer's alcohol (95%). Shake 2 min.
Maceration: seal, store cool and dark 4-6 weeks; shake gently once a week. Chill 24 h, filter through a coffee filter, rest 48 h before wearing.
Patch test: dab one drop of the diluted blend on your inner forearm; wait 24 h. No redness or itch = safe to wear. Never apply the undiluted concentrate; bergamot can sensitise skin in sun, so use the bergaptene-free grade and skip sun for 12 h after spraying."""

MAX_CHARS = 1000  # gate: entry.txt must be UTF-8 text of 1-1000 chars


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
