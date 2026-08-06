# Exercise 07 - Swap First and Last Elements

numbers = []

count = 1

while count <= 10:
    number = int(input(f"Enter integer {count}: "))
    numbers.append(number)
    count = count + 1

print(f"\nOriginal list: {numbers}")

temp = numbers[0]
numbers[0] = numbers[len(numbers) - 1]
numbers[len(numbers) - 1] = temp

print(f"List after swapping first and last: {numbers}")