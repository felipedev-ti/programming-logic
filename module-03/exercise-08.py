# Exercise 08 - Theater Ticket Discount

ticket_price = float(input("Enter the ticket price: "))
profession = input("Enter the profession (student/teacher/firefighter/artist/other): ")
age = int(input("Enter the age: "))

final_price = ticket_price

if profession == "student" or profession == "teacher":
    final_price = final_price / 2

elif profession == "firefighter":
    final_price = final_price - 15

elif profession == "artist":
    final_price = final_price - 10

if age >= 60 or age <= 10:
    final_price = final_price - 20

print("Final ticket price: $ {:.2f}".format(final_price))