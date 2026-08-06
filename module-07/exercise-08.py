# Exercise 08 - Invert Signs of a List (Flag-Controlled Loop)

numbers = []

number = int(input("Enter an integer (or 0 to stop): "))

while number != 0:
    numbers.append(number)
    number = int(input("Enter an integer (or 0 to stop): "))

print(f"\nOriginal list: {numbers}")

index = 0

while index < len(numbers):
    numbers[index] = numbers[index] * -1
    index = index + 1

print(f"List with inverted signs: {numbers}")