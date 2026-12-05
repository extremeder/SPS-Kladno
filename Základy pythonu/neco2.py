nakup = ["M4", "AK-47", "AWP"]
nakup.remove("M4")
nakup.sort()

for i, polozka in enumerate(nakup, start=1):
    print(f"{i}. {polozka}")

print(flen(nakup))
