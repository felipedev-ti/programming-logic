# Exercise 08 - Transportation Cost Matrix

matrix = []

row = 0

# Read the matrix
while row < 3:

    line = []

    column = 0

    while column < 3:

        value = float(input("Enter the value: "))

        line.append(value)

        column = column + 1

    matrix.append(line)

    row = row + 1

# Display the main diagonal
print("\nMain Diagonal")

row = 0
diagonal_sum = 0

while row < len(matrix):

    print(matrix[row][row])

    diagonal_sum = diagonal_sum + matrix[row][row]

    row = row + 1

print("\nSum of the main diagonal:", diagonal_sum)