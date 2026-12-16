import os

LINE = "By 2030, my password manager will need its own password manager — and both will lock me out for my own security."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)



