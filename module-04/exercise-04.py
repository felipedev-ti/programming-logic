# Exercise 04 - Conference Registration

category = input("Enter your category (student/teacher/professional): ")
mini_courses = input("Do you want to attend the mini-courses? (S/N): ")
translation = input("Do you need simultaneous translation? (S/N): ")

if category == "student" or category == "teacher":
    registration_fee = 100.00
else:
    registration_fee = 150.00

if mini_courses == "S":
    registration_fee = registration_fee + 50.00

if translation == "S":
    registration_fee = registration_fee + 20.00

print("Registration fee: $ {:.2f}".format(registration_fee))