# Exercise 01 - Chess Championship

players = []

count = 1

# Read the players' data
while count <= 10:

    name = input("Enter the player's name: ")
    wins = int(input("Enter the number of wins: "))
    losses = int(input("Enter the number of losses: "))
    draws = int(input("Enter the number of draws: "))

    players.append([name, wins, losses, draws])

    count = count + 1

# Calculate the total score
index = 0

while index < len(players):

    score = (players[index][1] * 3) + players[index][3]

    players[index].append(score)

    index = index + 1

# Display the players' names and scores
print("\nPlayers and Scores")

index = 0

while index < len(players):

    print(players[index][0], "-", players[index][4], "points")

    index = index + 1

# Find the highest score
highest_score = players[0][4]

index = 1

while index < len(players):

    if players[index][4] > highest_score:
        highest_score = players[index][4]

    index = index + 1

print("\nHighest score:", highest_score)

# Display the players with the highest score
print("Player(s) with the highest score:")

index = 0

while index < len(players):

    if players[index][4] == highest_score:
        print(players[index][0])

    index = index + 1