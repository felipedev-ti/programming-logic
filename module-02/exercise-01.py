# Exercise 01 - Even Sum

number1 = float(input("Enter the first number: "))
number2 = float(input("Enter the second number: "))

sum = number1 + number2

print("Sum:", sum)

if sum % 2 == 0:
    half = sum / 2
    print("Half of the sum:", half)