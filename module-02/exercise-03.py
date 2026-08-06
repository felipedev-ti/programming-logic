# Exercise 03 - Division

first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))

if second_number == 0:
    print("Division by zero is not allowed!")
else:
    division = first_number / second_number
    print("Division:", division)