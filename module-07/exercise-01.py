# Exercise 01 - List of 6 Integers

numbers = []

count = 1

while count <= 6:
    number = int(input(f"Enter integer {count}: "))
    numbers.append(number)
    count = count + 1

print("\nElements of the list:")
index = 0
while index < len(numbers):
    print(numbers[index])
    index = index + 1

print("\nFirst 3 elements:")
index = 0
while index < 3:
    print(numbers[index])
    index = index + 1

even_sum = 0
index = 0
while index < len(numbers):
    if numbers[index] % 2 == 0:
        even_sum = even_sum + numbers[index]
    else:
        even_sum = even_sum
    index = index + 1

print(f"\nSum of the even elements: {even_sum}")