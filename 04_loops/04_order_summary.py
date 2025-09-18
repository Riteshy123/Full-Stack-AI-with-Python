# Zip can combine the list

names = ["Ritesh", "Meera", "Sam", "Ali"]
bills = [550,70,100,55]

for name, amount in zip(names, bills):
    print(f"{name} paid {amount} rupees")