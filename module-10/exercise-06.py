# Exercise 06 - Tic-Tac-Toe Board

board = []

number = 1
row = 0

# Fill the matrix
while row < 3:

    line = []

    column = 0

    while column < 3:

        line.append(number)

        number = number + 1
        column = column + 1

    board.append(line)

    row = row + 1

# Display the board
print("Tic-Tac-Toe Board")

row = 0

while row < len(board):

    column = 0

    while column < len(board[row]):

        print(board[row][column], end=" ")

        column = column + 1

    print()

    row = row + 1