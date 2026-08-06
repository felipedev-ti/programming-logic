# Exercise 07 - Ox Auction Weight

weight = 0.0
highest_weight = 0.0
count = 1

while count <= 10:
    weight = float(input(f"Enter the weight of ox {count} (kg): "))

    if count == 1:
        highest_weight = weight
    elif weight > highest_weight:
        highest_weight = weight
    else:
        highest_weight = highest_weight

    count = count + 1

print(f"\nThe highest weight among the 10 oxen sold at the auction is {highest_weight} kg")