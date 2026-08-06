# Exercise 06 - Patient BMI

count = 1
lowest_bmi = 0

while count <= 10:

    name = input("Enter the patient's name: ")
    weight = float(input("Enter the weight (kg): "))
    height = float(input("Enter the height (m): "))

    bmi = weight / (height ** 2)

    if count == 1:
        lowest_bmi = bmi

    elif bmi < lowest_bmi:
        lowest_bmi = bmi

    if bmi < 18.5:
        category = "Underweight"

    elif bmi < 25:
        category = "Normal weight"

    elif bmi < 30:
        category = "Overweight"

    else:
        category = "Obesity"

    print(name, "-", category)

    count = count + 1

print("Lowest BMI:", lowest_bmi)