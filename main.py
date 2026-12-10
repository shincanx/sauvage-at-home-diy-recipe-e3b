"""Daytime Sauvage-inspired DIY recipe: 30 ml EDT at 10%.

Writes the recipe to entry.txt inside $MAKEFUN_OUTPUT_DIR and prints it.
"""

import os

RECIPE_PARTS = [
    "Daytime Sauvage EDT, 30 ml at 10%. In a glass bottle blend base first: "
    "0.5 ml ambroxan 10% solution, 0.2 ml vanilla absolute; then heart: "
    "0.6 ml lavender, 0.3 ml Sichuan pepper CO2, 0.2 ml star anise; then top: "
    "1.2 ml Calabrian bergamot - 3.0 ml concentrate.",
    "Cap and rest the concentrate 24 hours so the notes marry, then add "
    "27 ml perfumer's alcohol (190 proof), shake 30 seconds.",
    "Macerate 14 days in a cool dark place, shaking daily. Chill 24 hours, "
    "filter through a coffee filter, bottle.",
    "Patch-test on inner arm 24 hours before wearing; alcohol is flammable "
    "- blend away from flame with the window open; store sealed upright, "
    "out of reach of children.",
]

RECIPE = " ".join(RECIPE_PARTS)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE)


if __name__ == "__main__":
    main()
