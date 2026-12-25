import os

ENTRY = "Sorry I'm late \u2014 my cat sat on my shoes, pocketed the tuna bribe, then held out for dessert; apparently my 9 a.m. was the appetizer."

if not 1 <= len(ENTRY) <= 159 or "\n" in ENTRY or "\r" in ENTRY:
    raise ValueError("ENTRY must be 1-159 characters on a single line")

output_path = os.environ.get("ENTRY_TXT", "/output/entry.txt")
os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)

with open(output_path, "w", encoding="utf-8", newline="") as output_file:
    output_file.write(ENTRY)
