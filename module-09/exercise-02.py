# Exercise 02 - Temperature Monitoring

cities = []

count = 1

# Read the city data
while count <= 7:

    city = input("Enter the city name: ")
    day1 = float(input("Enter the temperature for day 1: "))
    day2 = float(input("Enter the temperature for day 2: "))
    day3 = float(input("Enter the temperature for day 3: "))

    cities.append([city, day1, day2, day3])

    count = count + 1

# Calculate the average temperature
index = 0

while index < len(cities):

    average = (cities[index][1] + cities[index][2] + cities[index][3]) / 3

    cities[index].append(average)

    index = index + 1

# Display the cities and their average temperatures
print("\nCities and Average Temperatures")

index = 0

while index < len(cities):

    print(cities[index][0], "-", "{:.2f}".format(cities[index][4]), "°C")

    index = index + 1

# Find the highest average temperature
highest_average = cities[0][4]

index = 1

while index < len(cities):

    if cities[index][4] > highest_average:
        highest_average = cities[index][4]

    index = index + 1

# Find the lowest average temperature
lowest_average = cities[0][4]

index = 1

while index < len(cities):

    if cities[index][4] < lowest_average:
        lowest_average = cities[index][4]

    index = index + 1

# Display the cities with the highest average temperature
print("\nCity(ies) with the highest average temperature:")

index = 0

while index < len(cities):

    if cities[index][4] == highest_average:
        print(cities[index][0])

    index = index + 1

# Display the cities with the lowest average temperature
print("\nCity(ies) with the lowest average temperature:")

index = 0

while index < len(cities):

    if cities[index][4] == lowest_average:
        print(cities[index][0])

    index = index + 1