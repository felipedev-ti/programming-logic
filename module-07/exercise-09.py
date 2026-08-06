# Exercise 09 - Splitting List by Even and Odd Positions

numbers = []

count = 1

while count <= 20:
    number = int(input(f"Enter integer {count}: "))
    numbers.append(number)
    count = count + 1

print(f"\nList: {numbers}")

listaA = []
listaB = []

index = 0

while index < len(numbers):
    if index % 2 == 0:
        listaA.append(numbers[index])
    else:
        listaB.append(numbers[index])
    index = index + 1

print(f"\nlistaA (even positions): {listaA}")
print(f"listaB (odd positions): {listaB}")