# Exercise 08 - Age Comparison

day1 = int(input("Enter the birth day of person 1: "))
month1 = int(input("Enter the birth month of person 1: "))
year1 = int(input("Enter the birth year of person 1: "))

day2 = int(input("Enter the birth day of person 2: "))
month2 = int(input("Enter the birth month of person 2: "))
year2 = int(input("Enter the birth year of person 2: "))

if year1 < year2:
    print("Person 1 is older.")

elif year1 > year2:
    print("Person 2 is older.")

else:
    if month1 < month2:
        print("Person 1 is older.")

    elif month1 > month2:
        print("Person 2 is older.")

    else:
        if day1 < day2:
            print("Person 1 is older.")

        elif day1 > day2:
            print("Person 2 is older.")

        else:
            print("Both people are the same age.")