# Exercise 04 - Student Averages and Class Average

grades = []

count = 1

while count <= 5:
    grade = float(input(f"Enter the average grade of student {count}: "))
    grades.append(grade)
    count = count + 1

grades_sum = 0.0
index = 0

while index < len(grades):
    grades_sum = grades_sum + grades[index]
    index = index + 1

class_average = grades_sum / len(grades)

print(f"\nClass average: {class_average:.2f}")

above_average_count = 0
index = 0

while index < len(grades):
    if grades[index] > class_average:
        above_average_count = above_average_count + 1
    else:
        above_average_count = above_average_count
    index = index + 1

print(f"Number of students with a grade above the class average: {above_average_count}")