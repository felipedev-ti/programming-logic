# Exercise 02 - Greeting

gender = input("Enter your gender (F/M): ")
shift = input("Enter your shift (M/V): ")

if gender == "F" and shift == "M":
    print("Good morning, dear!")

elif gender == "M" and shift == "M":
    print("Good morning, dear!")

elif gender == "F" and shift == "V":
    print("Good afternoon, dear!")

else:
    print("Good afternoon, dear!")