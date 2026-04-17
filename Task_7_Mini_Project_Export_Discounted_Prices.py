prices = {
    "Mouse": 500,
    "Keyboard": 800,
    "Monitor": 7000,
    "Pendrive": 400,
    "Camera": 5000
}

discount_percent = float(input("Enter discount percentage (e.g., 10 for 10%): "))
multiplier = 1 - (discount_percent / 100)

discounted_total = 0

with open("discount_report.txt", "w") as file:
    file.write("Product | Original Price | Discounted Price\n")
    file.write("-" * 45 + "\n")
    
    for product, price in prices.items():
        d_price = price * multiplier
        discounted_total += d_price
        file.write(f"{product} | {price} | {d_price:.2f}\n")
    
    # Extra: Summary at the bottom
    avg_discounted = discounted_total / len(prices)
    file.write("\n--- Summary ---")
    file.write(f"\nTotal Items: {len(prices)}")
    file.write(f"\nAverage Discounted Price: {avg_discounted:.2f}")

# Read back and print
print("\nGenerated Report:")
with open("discount_report.txt", "r") as file:
    print(file.read())