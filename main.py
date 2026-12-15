import os

line = "Good morning. I stayed up all night watching you sleep, and I still beat you up."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
