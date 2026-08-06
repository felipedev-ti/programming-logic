# Exercise 07 - Medicine Dosage

age = int(input("Enter the patient's age: "))
weight = float(input("Enter the patient's weight (kg): "))

if age >= 12:

    if weight <= 60:
        drops = 30
    else:
        drops = 40

else:

    if weight <= 10:
        drops = 5

    elif weight <= 20:
        drops = 10

    elif weight <= 30:
        drops = 15

    else:
        drops = 20

print("Recommended dosage:", drops, "drops")