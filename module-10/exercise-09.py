# Exercise 09 - Number Average

total = 0
count = 0

value = input("Enter a number or 'end' to finish: ")

while value != "end":

    number = float(value)

    total = total + number
    count = count + 1

    value = input("Enter a number or 'end' to finish: ")

if count > 0:

    average = total / count

    print("Valid numbers:", count)
    print("Average:", "{:.2f}".format(average))

else:

    print("No valid numbers were entered.")