#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams.

Writes one short recipe to /output/entry.txt (gate: UTF-8, 1-500
characters). Falls back to ./out/entry.txt when /output is unavailable,
so the same program can be verified locally. Deterministic: the text
is a constant, with no clock, randomness, network, or input.
"""

import os
from pathlib import Path

# Recipe arithmetic, checked by hand:
#   4 g matcha + 50 g water + 8 g honey + 170 g milk + 120 g ice = 352 g
#   water split for the paste-first whisk: 15 g + 35 g = 50 g
#   matcha : water : milk = 4 : 50 : 170
TEXT = (
    "Iced Matcha Latte (352g)\n"
    "4g ceremonial matcha, 50g water at 75°C, 8g honey, "
    "170g cold whole milk, 120g ice.\n"
    "1. Sift matcha into a bowl, stir in 15g of the water to a smooth "
    "paste, then add the other 35g.\n"
    "2. Whisk in a W motion 25 seconds until frothy and lump-free; "
    "stir in honey.\n"
    "3. Ice in a 400ml glass, add milk, then slowly pour matcha "
    "over the ice to layer green on white. Stir to drink.\n"
    "Tip: 75°C, never boiling—hotter water makes matcha bitter and "
    "dull; 4:50:170 stays vivid, not milky.\n"
)


def write_entry() -> Path:
    for directory in (Path("/output"), Path("./out")):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_text(TEXT, encoding="utf-8", newline="\n")
            os.chmod(target, 0o644)
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./out")


if __name__ == "__main__":
    write_entry()
