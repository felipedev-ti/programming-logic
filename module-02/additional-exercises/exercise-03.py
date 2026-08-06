# Additional Exercise 03 - Random Number Comparison

import random

# Generate a random number between 1 and 10
random_number = random.randint(1, 10)

user_number = int(input("Enter a number between 1 and 10: "))

if user_number > random_number:
    print("The entered number is greater than the random number.")

elif user_number < random_number:
    print("The entered number is smaller than the random number.")

else:
    print("The entered number is equal to the random number.")