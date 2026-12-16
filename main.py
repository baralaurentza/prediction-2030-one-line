import os

# Revision: tightened the turn — the two managers now conspire.
LINE = "By 2030, my password manager will have its own password manager, and together they'll lock me out for my own security."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
