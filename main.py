import os

line = "Sorry it's late: I snoozed my 9 a.m. alarm three times like a terms-and-conditions box, then spent 40 minutes shower-rehearsing this excuse instead of finishing — it's in your inbox now."
print(line)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
os.chmod("/output/entry.txt", 0o644)
