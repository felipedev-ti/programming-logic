# Exercise 04 - Number Analysis

num = int(input("Enter a number: "))

if num > 0:
    double = num * 2
    print("The number is positive.")
    print("Double:", double)

elif num < 0:
    print("The number is negative.")

    if num % 2 == 0:
        print("The number is even.")
    else:
        print("The number is odd.")

else:
    print("The number is zero.")