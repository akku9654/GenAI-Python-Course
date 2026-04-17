# Task 4: Generate Summary Report from File

with open("sales_data.txt", "r") as file:
    sales_values = [int(line.strip()) for line in file.readlines()]

total_sales = sum(sales_values)
highest = max(sales_values)
lowest = min(sales_values)
average = total_sales / len(sales_values)

print("--- Sales Summary Report ---")
print(f"Total Sales: {total_sales}")
print(f"Highest Sale: {highest}")
print(f"Lowest Sale: {lowest}")
print(f"Average Sale: {average:.2f}")