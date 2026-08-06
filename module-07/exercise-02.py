# Exercise 02 - List Reading with Flag (0 to Stop)

numbers = []

number = int(input("Enter a number (or 0 to stop): "))

while number != 0:
    numbers.append(number)
    number = int(input("Enter a number (or 0 to stop): "))

print(f"\nList: {numbers}")

print("\nElements of the list:")
index = 0
while index < len(numbers):
    print(numbers[index])
    index = index + 1