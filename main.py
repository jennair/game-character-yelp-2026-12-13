"""Entry for the make.fun bounty: Your Game Character's One-Line Yelp Review of How You Play.

Writes the character's two-star review of its player (167 of the 199
characters allowed) to $OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os

# Two mechanisms only the character can report: the 214 spike-pit deaths
# and the 99 hoarded healing potions, reversed by "later" being its funeral.
TEXT = "★★☆☆☆ He has died to the same spike pit 214 times, owns 99 healing potions he is 'saving for later,' and later is apparently my funeral. Would not be controlled again."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
