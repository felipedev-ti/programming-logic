# Exercise 04 - Energy Consumption Analysis

apartments = [
    ["101", 320, 290, 310],
    ["102", 180, 200, 175],
    ["103", 410, 390, 420],
    ["104", 260, 240, 280],
    ["105", 150, 160, 145]
]

index = 0
total_consumption = 0

# Calculate the total and average consumption
while index < len(apartments):

    total = apartments[index][1] + apartments[index][2] + apartments[index][3]
    average = total / 3

    apartments[index].append(total)
    apartments[index].append(average)

    total_consumption = total_consumption + total

    index = index + 1

# Display the apartment data
print("Apartment Consumption")

index = 0

while index < len(apartments):

    print("Apartment:", apartments[index][0])
    print("Total consumption:", apartments[index][4], "kWh")
    print("Average consumption:", "{:.2f}".format(apartments[index][5]), "kWh")
    print()

    index = index + 1

# Calculate the overall average consumption
overall_average = total_consumption / len(apartments)

print("Overall average consumption:", "{:.2f}".format(overall_average), "kWh")
print()

# Display apartments above the overall average
print("Apartments above the overall average:")

index = 0

while index < len(apartments):

    if apartments[index][4] > overall_average:
        print(apartments[index][0])

    index = index + 1