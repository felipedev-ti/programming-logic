# Exercise 04 - Number Analysis

first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))
third_number = float(input("Enter the third number: "))

if first_number != 0 and second_number != 0 and third_number != 0:
    print("All numbers are different from zero.")

    if first_number > 0 and second_number > 0 and third_number > 0:
        result = first_number * second_number * third_number

    elif first_number < 0 and second_number < 0 and third_number < 0:
        result = (first_number + second_number + third_number) / 3

    else:
        result = first_number + second_number + third_number

    print("Result:", result)

else:
    print("All numbers must be different from zero.")