# value = 13

# remainder = value%5

# print(f"The remainder is {remainder}")

# walrus operator

value = 13

if (remainder := value % 5):
    print(f"Not divisible, remainder is {remainder}")
    
available_sizes = ["small", "medium", "large"]

if(requested_size := input("Enter your cup size:")) in available_sizes:
    print(f"Serving {requested_size} chai")
else:
    print(f"size is unavailable - {requested_size}")


# same code without walrus operator
requested_size = input("Enter your cup size:")

if requested_size in available_sizes:
    print(f"Serving {requested_size} chai")
else:
    print(f"size is unavailable - {requested_size}")
