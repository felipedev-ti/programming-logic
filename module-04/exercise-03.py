# Exercise 03 - Body Mass Index

weight = float(input("Enter your weight (kg): "))
height = float(input("Enter your height (m): "))

bmi = weight / (height ** 2)

print("BMI: {:.2f}".format(bmi))

if bmi < 18.5:
    print("Underweight")

elif bmi < 25:
    print("Normal weight")

elif bmi < 30:
    print("Overweight")

else:
    print("Obesity")