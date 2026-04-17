import math_utils
from math_utils import square
import string_utils
import shop_package.discount as disc
from shop_package.billing import calculate_total, apply_tax

print("--- Math Utils ---")
print(f"Add: {math_utils.add(10, 5)}")
print(f"Subtract: {math_utils.subtract(10, 5)}")
print(f"Square: {square(4)}")

print("\n--- String Utils ---")
sample_text = "hello python world"
print(f"Capitalized: {string_utils.capitalize_words(sample_text)}")
print(f"Reversed: {string_utils.reverse_string(sample_text)}")
print(f"Word Count: {string_utils.word_count(sample_text)}")

print("\n--- Shop Package ---")
prices = [100, 200, 300]
total = calculate_total(prices)
taxed_total = apply_tax(total)

print(f"Subtotal: {total}")
print(f"Total with Tax: {taxed_total}")
print(f"10% Discount on Taxed Total: {disc.apply_discount(taxed_total, 10)}")
print(f"Flat Discount on Subtotal: {disc.flat_discount(total)}")