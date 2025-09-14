#Tuple

masala_spices = ("cardamom", "cloves", "cinnamon")

print(f"the masala spices are: {masala_spices}")

#unpacking
(spice1, spice2, spice3) = masala_spices

print(f"Main masala spices: {spice1}, {spice2}, {spice3}")

print(f"Main masala spices: {spice1}, {spice2}, {spice3}")

ginger_ratio, cadramom_ratio = 2,1
print(f"Ratio is G : {ginger_ratio} and C: {cadramom_ratio}")

ginger_ratio, cadramom_ratio = cadramom_ratio, ginger_ratio
print(f"Ratio is G : {ginger_ratio} and C: {cadramom_ratio}")
