new_sales = [5000, 2500, 1700]

# Append to file
with open("sales_data.txt", "a") as file:
    for sale in new_sales:
        file.write(f"{sale}\n")

# Reopen and print updated file
print("Updated sales_data.txt contents:")
line_count = 0
with open("sales_data.txt", "r") as file:
    for line in file:
        print(line.strip())
        line_count += 1

# Extra: Total number of lines
print(f"\nTotal number of sales records: {line_count}")