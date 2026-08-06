# Exercise 03 - List Analysis (Max, Sum of Positives, First 5, Even Positions)

lista = [10, 5, 8, 20, 50, 10, 5, 8, 8, 60, 10, 5, 5, 3, 50]

highest_element = lista[0]
positive_sum = 0
index = 0

while index < len(lista):
    if lista[index] > highest_element:
        highest_element = lista[index]
    else:
        highest_element = highest_element

    if lista[index] > 0:
        positive_sum = positive_sum + lista[index]
    else:
        positive_sum = positive_sum

    index = index + 1

print(f"Highest element: {highest_element}")
print(f"Sum of positive elements: {positive_sum}")

print("\nFirst 5 elements:")
index = 0
while index < 5 and index < len(lista):
    print(lista[index])
    index = index + 1

print("\nPositions of even elements:")
index = 0
while index < len(lista):
    if lista[index] % 2 == 0:
        print(index)
    else:
        index = index
    index = index + 1