# Set

essential_spices = {"cardamom", "ginger", "cinnamon"}
optional_spices = {"cloves", "ginger", "black pepper"}

#union
all_spices = essential_spices | optional_spices
print(f"All spices are: {all_spices}")

#intersection
common_spices = essential_spices & optional_spices
print(f"common spices are: {common_spices}")

only_in_essential = essential_spices - optional_spices
print(f"Only in essential spices: {only_in_essential}")

#Membership test
print(f"Is 'cloves' in essential spices? {'cloves' in essential_spices}")


