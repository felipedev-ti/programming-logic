# Exercise 03 - Temperature Matrix

temperature_matrix = []

count = 1

# Read the temperatures
while count <= 4:

    temperature = float(input("Enter the temperature: "))

    temperature_matrix.append([temperature])

    count = count + 1

# Display the matrix
print("\nTemperature Matrix")

row = 0

while row < len(temperature_matrix):

    column = 0

    while column < len(temperature_matrix[row]):

        print(temperature_matrix[row][column], end=" ")

        column = column + 1

    print()

    row = row + 1