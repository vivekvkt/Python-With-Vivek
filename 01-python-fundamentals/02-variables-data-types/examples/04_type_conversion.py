"""Demonstrate explicit type conversion and conversion errors."""

age_text = "25"
age = int(age_text)
price = float("99.50")
label = str(100)

print(age, type(age).__name__)
print(price, type(price).__name__)
print(label, type(label).__name__)

try:
    invalid_number = int("hello")
except ValueError as error:
    print("Conversion failed:", error)
