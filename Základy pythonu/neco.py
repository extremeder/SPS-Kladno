misto = input("Kde se nachazis?: ")
rychlost = int(input("Jak rychle jedes?: "))

dalnice = 130
mimo_obec = 90
obec = 50

if misto == "dalnice":
    if rychlost <= dalnice:
        print("ok")
    else:
        print("Sniz si rychlost")
elif misto == "mimo obec":
    if rychlost <= mimo_obec:
        print("ok")
    else:
        print("sniz si rychlost")
elif misto == "obec":
    if rychlost <= obec:
        print("ok")
    else:
        print("sniz si rychlost")

else:
    print("Nezname misto, ale stejne si hlidej rychlost")