import os

# One line: security tooling multiplies until it locks out its owner.
LINE = "By 2030, my password manager will have its own password manager, and together they'll lock me out for my own security."

# Revision: the two managers now conspire.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
