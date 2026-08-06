# Exercise 05 - Successive Division by Two

number = float(input("Enter a number: "))
division_count = 0

while number >= 1:
    number = number / 2
    division_count = division_count + 1

print(f"\nResult of the last division: {number}")
print(f"Number of divisions performed: {division_count}")