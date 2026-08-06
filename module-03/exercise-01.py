# Exercise 01 - Safe Driving Check

seat_belt = input("Are you wearing a seat belt? (s/n): ")
sober = input("Are you sober? (s/n): ")
car_inspection = input("Is the car inspection up to date? (s/n): ")

if seat_belt == "s" and sober == "s" and car_inspection == "s":
    print("The driver is able to drive safely.")
else:
    print("The driver is not able to drive safely.")