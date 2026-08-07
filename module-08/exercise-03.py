# Exercise 03 - Flower Shop

flowers = []

continue_option = "S"

# Read the flower data
while continue_option == "S":

    name = input("Enter the flower name: ")
    unit_price = float(input("Enter the unit price: "))

    flowers.append([name, unit_price])

    continue_option = input("Do you want to add another flower? (S/N): ")

# Print the registered flowers
print("\nRegistered Flowers")

index = 0

while index < len(flowers):

    print("Flower", index)
    print("Name:", flowers[index][0])
    print("Unit price: $ {:.2f}".format(flowers[index][1]))
    print()

    index = index + 1

# Print the bouquet value
print("Final Report")

index = 0

while index < len(flowers):

    bouquet_price = flowers[index][1] * 12

    print(index, "-", flowers[index][0], "- Bouquet price: $ {:.2f}".format(bouquet_price))

    index = index + 1

# Find the highest price
highest_price = flowers[0][1]

index = 1

while index < len(flowers):

    if flowers[index][1] > highest_price:
        highest_price = flowers[index][1]

    index = index + 1

# Print the most expensive flowers
print("\nMost expensive flower(s):")

index = 0

while index < len(flowers):

    if flowers[index][1] == highest_price:
        print(flowers[index][0])

    index = index + 1

print("Highest price: $ {:.2f}".format(highest_price))