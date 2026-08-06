# Exercise 02 - Count Zeros

first_number = int(input("Enter the first number: "))
second_number = int(input("Enter the second number: "))
third_number = int(input("Enter the third number: "))
fourth_number = int(input("Enter the fourth number: "))

zero_count = 0

if first_number == 0:
    zero_count = zero_count + 1

if second_number == 0:
    zero_count = zero_count + 1

if third_number == 0:
    zero_count = zero_count + 1

if fourth_number == 0:
    zero_count = zero_count + 1

print("Number of zeros:", zero_count)