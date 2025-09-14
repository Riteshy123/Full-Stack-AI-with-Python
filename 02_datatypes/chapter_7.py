
ingredients = ["water", "milk", "black tea"]
ingredients.append("sugar")

#print(f"Ingredients are: {ingredients}");

ingredients.remove("black tea");
#print(f"Ingredients are: {ingredients}");

spice_options = ["ginger", "cardamom"]
chai_ingredients = ["milk", "water"]

chai_ingredients.extend(spice_options)

#print(f"Ingredients are: {chai_ingredients}")

chai_ingredients.insert(3, "black tea")
#print(f"Ingredients are: {chai_ingredients}")

# Method
last_added = chai_ingredients.pop()
print(f"Last added: {last_added}")

chai_ingredients.reverse()
print(f"Reversed Ingredients are: {chai_ingredients}")

chai_ingredients.sort()
print(f"Sorted Ingredients are: {chai_ingredients}")

sugar_level = [1,2,3,4,5]

print(f"Maximum sugar level: {max(sugar_level)}")
print(f"Minimum sugar level: {min(sugar_level)}")

#Operator overloading

base_liquid = ["water", "milk"]
extra_flavor = ["ginger"]

full_liquid_mix = base_liquid + extra_flavor
print(f"Liquid Mix: {full_liquid_mix}")

strong_brew = ["black tea", "water"]*3
print(f"String brew: {strong_brew}")