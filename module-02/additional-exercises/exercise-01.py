# Additional Exercise 01 - Even Sum

first_number = int(input("Enter the first number: "))
second_number = int(input("Enter the second number: "))

sum = first_number + second_number

print("Sum:", sum)

if sum % 2 == 0:
    half = sum / 2
    print("Half of the sum:", half)