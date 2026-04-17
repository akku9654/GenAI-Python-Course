products = []
for i in range(3):
    name = input(f"Enter name for product {i+1}: ")
    price = input(f"Enter price for product {i+1}: ")
    products.append(f"{name} | {price}")

with open("products.txt", "w") as file:
    for item in products:
        file.write(item + "\n")

print("\n--- Reading products.txt ---")
with open("products.txt", "r") as file:
    for line in file:
        print(line.strip())