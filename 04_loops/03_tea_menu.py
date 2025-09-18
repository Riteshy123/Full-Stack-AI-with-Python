# Why to use enumerate

menu = ["Green", "Lemon", "Spiced", "Mint"]

print(list(enumerate(menu)))

for idx, item in enumerate(menu, start=1):
    print(f"{idx} : {item} chai")