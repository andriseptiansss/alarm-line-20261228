import os

LINE = "It's 5:47. Nine more minutes, I skip the shower, eat toast in the car, and I'm only a little bit fired."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
