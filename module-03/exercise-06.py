# Exercise 06 - Calculator Menu
# so (somation), su (subtraction), pr (product), di (division)

option = input("Choose an option (so/su/pr/di): ")

if option == "so":
    first_number = float(input("Enter the first number: "))
    second_number = float(input("Enter the second number: "))

    result = first_number + second_number
    print("Result:", result)

elif option == "su":
    first_number = float(input("Enter the first number: "))
    second_number = float(input("Enter the second number: "))

    if first_number > second_number:
        result = first_number - second_number
    else:
        result = second_number - first_number

    print("Result:", result)

elif option == "pr":
    first_number = float(input("Enter the first number: "))
    second_number = float(input("Enter the second number: "))

    result = first_number * second_number
    print("Result:", result)

elif option == "di":
    first_number = float(input("Enter the first number: "))
    second_number = float(input("Enter the second number: "))

    if second_number == 0:
        print("Division by zero is not allowed!")
    else:
        result = first_number / second_number
        print("Result:", result)

else:
    print("Invalid option.")