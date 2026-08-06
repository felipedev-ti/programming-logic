# Exercise 10 - Oldest Person

name = ""
age = 0
oldest_name = ""
oldest_age = 0
count = 1

while count <= 100:
    name = input(f"\nEnter the name of person {count}: ")
    age = int(input(f"Enter the age of person {count}: "))

    if count == 1:
        oldest_name = name
        oldest_age = age
    elif age > oldest_age:
        oldest_name = name
        oldest_age = age
    else:
        oldest_name = oldest_name
        oldest_age = oldest_age

    count = count + 1

print(f"\nThe oldest person is {oldest_name}, with {oldest_age} years old")