# Exercise 03 - Student Absence Survey

total_students = int(input("Enter the number of students in the class: "))

registration_number = 0
attendance_letter = ""

absent_count = 0
count = 1

while count <= total_students:
    registration_number = int(input(f"\nEnter the registration number of student {count}: "))
    attendance_letter = input("Enter the attendance letter (A - absent, P - present): ")

    if attendance_letter == "A" or attendance_letter == "a":
        absent_count = absent_count + 1
    else:
        absent_count = absent_count

    count = count + 1

absence_percentage = (absent_count / total_students) * 100

print(f"\nAbsence percentage: {absence_percentage:.2f}%")