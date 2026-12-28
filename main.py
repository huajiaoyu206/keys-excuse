import os

SENTENCE = (
    "In our defense, we were only following the grocery bags in, "
    "and nobody told us the door had already decided to lock itself behind us."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE + "\n")
