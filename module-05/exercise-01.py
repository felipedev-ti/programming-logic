# Exercise 01 - Number Analysis

count = 1
zero_count = 0
positive_sum = 0
negative_sum = 0
negative_count = 0

while count <= 6:

    number = int(input("Enter a number: "))

    if number > 0:
        print("Positive")
        positive_sum = positive_sum + number

    elif number < 0:
        print("Negative")
        negative_sum = negative_sum + number
        negative_count = negative_count + 1

    else:
        print("Zero")
        zero_count = zero_count + 1

    count = count + 1

print("Number of zeros:", zero_count)
print("Sum of positive numbers:", positive_sum)

if negative_count > 0:
    negative_average = negative_sum / negative_count
    print("Average of negative numbers:", negative_average)
else:
    print("There are no negative numbers.")