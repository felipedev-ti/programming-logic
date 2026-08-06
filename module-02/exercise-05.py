# Exercise 05 - Number Ordering

first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))
code = input("Enter the code (c/d): ")

if code == "c":
    if first_number < second_number:
        print(first_number, second_number)
    else:
        print(second_number, first_number)

elif code == "d":
    if first_number > second_number:
        print(first_number, second_number)
    else:
        print(second_number, first_number)

else:
    print("Invalid code.")