# Exercise 01 - Ascending Order

first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))
third_number = float(input("Enter the third number: "))

if first_number < second_number and second_number < third_number:
    print("Ascending order.")
else:
    print("The numbers are not in ascending order.")