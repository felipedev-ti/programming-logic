# Exercise 05 - Number Guessing Game

import random

play_again = "s"

while play_again == "s":
    secret_number = random.randint(0, 100)
    guess = -1
    attempts = 0

    while guess != secret_number:
        guess = int(input("Enter your guess (0 to 100): "))
        attempts = attempts + 1

        if guess < secret_number:
            print("The number is higher than that")
        elif guess > secret_number:
            print("The number is lower than that")
        else:
            print("\n****************************************")
            print(f"Parabéns!!!! O número correto é {secret_number}")
            print(f"Quantidade de tentativas --> {attempts}")
            print("****************************************")

    play_again = input("\nJogar novamente? (s/n): ")