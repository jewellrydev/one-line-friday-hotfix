import os

ENTRY = "Fix Friday 5 PM deploy that killed checkout"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
