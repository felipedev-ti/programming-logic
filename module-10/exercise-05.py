# Exercise 05 - Grade Average

grade = 0
grade_count = 0
grade_sum = 0

while grade >= 0:

    grade = float(input("Enter a grade (-1 to finish): "))

    if grade >= 0:

        grade_sum = grade_sum + grade
        grade_count = grade_count + 1

print("Valid grades:", grade_count)

if grade_count > 0:

    average = grade_sum / grade_count
    print("Average grade:", "{:.2f}".format(average))

else:

    print("No valid grades were entered.")