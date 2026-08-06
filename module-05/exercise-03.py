# Exercise 03 - People Analysis

count = 1
adult_women = 0
brazilian_men = 0
age_sum = 0

while count <= 15:

    age = int(input("Enter the age: "))
    nationality = input("Enter the nationality: ")
    gender = input("Enter the gender (F/M): ")

    if gender == "F" and age >= 18:
        adult_women = adult_women + 1

    if gender == "M" and nationality == "Brazilian" and age >= 20 and age <= 30:
        brazilian_men = brazilian_men + 1

    age_sum = age_sum + age

    count = count + 1

average_age = age_sum / 15

print("Adult women:", adult_women)
print("Brazilian men between 20 and 30 years old:", brazilian_men)
print("Average age:", average_age)