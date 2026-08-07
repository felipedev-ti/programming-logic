# Exercise 01 - Vase Production

vase_list = [
    ["V01", 100.00, 50.00],
    ["V02", 80.00, 25.00],
    ["V03", 110.00, 60.00],
    ["V04", 230.00, 100.00],
    ["V05", 25.00, 30.00]
]

index = 0
total_cost = 0

# Calculate the cost price of each vase
while index < len(vase_list):

    cost_price = vase_list[index][1] + vase_list[index][2]

    vase_list[index].append(cost_price)

    total_cost = total_cost + cost_price

    index = index + 1

# Print the code and cost price of each vase
index = 0

while index < len(vase_list):

    print("Code:", vase_list[index][0])
    print("Cost price: $ {:.2f}".format(vase_list[index][3]))
    print()

    index = index + 1

average_cost = total_cost / len(vase_list)

print("Average cost price: $ {:.2f}".format(average_cost))
print()

print("Vases with cost price below the average:")

index = 0

while index < len(vase_list):

    if vase_list[index][3] < average_cost:
        print(vase_list[index][0])

    index = index + 1