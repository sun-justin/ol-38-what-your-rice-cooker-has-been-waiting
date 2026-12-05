"""A rice cooker that kept its counsel for seven years, watching water
gauged by a fingertip dipped in like a dowser's rod, saying nothing
while the level stayed a guess. Tonight it finally testifies, and the
hard, scorched grains at the bottom are the evidence it kept."""

import os

ENTRY = "Seven years you measured the water with a finger like a fortune-teller, and tonight I say it: the finger lies, and the crunch is my witness."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
