import os

# Three-step rescue for the edible top layer of a scorched pot of rice.
# Gate: /output/entry.txt must be UTF-8, 1-280 characters. The text
# below is 277 characters including the final newline, exactly three
# numbered steps, plain English, ordinary tools only (lid, spoon,
# warm bowl, damp towel, fork).
# Why this order: heat off and no stirring keeps the scorch and its
# smoke from being dragged up through the good rice; spooning only
# the pale top layer and stopping above the crust keeps charred bits
# out; a damp towel under the lid traps the burnt smell while the
# rice rests, and fluffing grains apart with a fork keeps them
# separate instead of mushy.
TEXT = """1. Off the heat; don't stir. Lift the lid away and let smoke escape.
2. Spoon only pale top rice into a warm bowl, stopping above the crust; leave dark bits behind.
3. Cover with a damp towel and lid for 5 minutes, then fluff grains apart with a fork; towel traps burnt smell.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
