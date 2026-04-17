print("--- Reading entire file (.read) ---")
with open("sales_data.txt", "r") as file:
    print(file.read())

print("--- Reading first line (.readline) ---")
with open("sales_data.txt", "r") as file:
    print(file.readline().strip())

print("--- Reading all lines to list of integers (.readlines) ---")
with open("sales_data.txt", "r") as file:
    lines = file.readlines()
    sales_list = [int(line.strip()) for line in lines]
    print(f"List of integers: {sales_list}")