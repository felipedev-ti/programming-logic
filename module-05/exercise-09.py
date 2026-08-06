# Exercise 09 - Seller Monthly Salary

minimum_wage = float(input("Enter the minimum wage value: "))

name = ""
sector = ""
sales_total = 0.0
salary = 0.0

clothes_count = 0
shoes_count = 0
highest_shoes_salary = 0.0

count = 1

while count <= 30:
    name = input(f"\nEnter the name of seller {count}: ")
    sector = input("Enter the sector (r - clothes or c - shoes): ")
    sales_total = float(input("Enter the total sales amount: "))

    salary = minimum_wage + (0.08 * sales_total)
    print(f"Seller {name} has a monthly salary of {salary}")

    if sector == "r" or sector == "R":
        clothes_count = clothes_count + 1
    elif sector == "c" or sector == "C":
        shoes_count = shoes_count + 1
        if shoes_count == 1:
            highest_shoes_salary = salary
        elif salary > highest_shoes_salary:
            highest_shoes_salary = salary
        else:
            highest_shoes_salary = highest_shoes_salary
    else:
        print("Invalid sector entered")

    count = count + 1

clothes_percentage = (clothes_count / 30) * 100

print(f"\nPercentage of sellers in the clothes sector: {clothes_percentage}%")
print(f"The highest salary in the shoes sector is {highest_shoes_salary}")