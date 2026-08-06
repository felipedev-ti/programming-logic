# Additional Exercise 03 - Weighted Average

student_name = input("Enter the student's name: ")

grade1 = float(input("Enter the first grade: "))
grade2 = float(input("Enter the second grade: "))
grade3 = float(input("Enter the third grade: "))

weighted_average = (grade1 * 1 + grade2 * 2 + grade3 * 3) / 6

print(student_name, "has a weighted average of {:.2f}".format(weighted_average))