sales = [1200, 450, 980, 1500, 3000]

# Write to file
with open("sales_data.txt", "w") as file:
    for sale in sales:
        file.write(f"{sale}\n")

# Reopen and print contents
print("Contents of sales_data.txt:")
with open("sales_data.txt", "r") as file:
    print(file,file.read())