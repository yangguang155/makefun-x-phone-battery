import os

ENTRY = "At 3% I die so you can keep scrolling some random guy from high school reheating pasta at 2 a.m.—priorities noted, champ."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
print(ENTRY)
