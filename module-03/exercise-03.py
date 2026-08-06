# Exercise 03 - Number Range

number = int(input("Enter a number: "))

if number >= 10 and number <= 50:
    print("The number is between 10 and 50.")

elif number < 10:
    print("The number is before the interval.")

else:
    print("The number is after the interval.")