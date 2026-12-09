"""Wi-Fi Password Punchline Sprint — one-line comedy about Wi-Fi passwords.

Writes a single joke line to /output/entry.txt (gate: 1-140 UTF-8 chars).
"""

import os

LINE = "Mum set the Wi-Fi password to 'NiceTryDave'. Dave has typed it wrong eleven times this week."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

print(f"Wrote {len(LINE)} chars to /output/entry.txt")
