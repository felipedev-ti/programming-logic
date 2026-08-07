# Exercise 04 - Cake Sales

cakes = [
    ["Orange", 10, 8, 15.00],
    ["Chocolate", 20, 17, 12.00],
    ["Banana", 15, 10, 13.00],
    ["Cornmeal", 20, 17, 15.00],
    ["Corn", 15, 14, 13.00]
]

index = 0

# Calculate the remaining quantity and total profit
while index < len(cakes):

    remaining = cakes[index][1] - cakes[index][2]
    total_profit = cakes[index][2] * cakes[index][3]

    cakes[index].append(remaining)
    cakes[index].append(total_profit)

    index = index + 1

# Find the highest quantity sold
highest_sold = cakes[0][2]

index = 1

while index < len(cakes):

    if cakes[index][2] > highest_sold:
        highest_sold = cakes[index][2]

    index = index + 1

print("Highest quantity sold:", highest_sold)
print()

print("Cake(s) with the highest quantity sold:")

index = 0

while index < len(cakes):

    if cakes[index][2] == highest_sold:
        print(cakes[index][0])

    index = index + 1