# Exercise 01 - Employee Salaries (Flag-Controlled Loop)

name = ""
salary = 0.0

total_salaries = 0.0
employee_count = 0

highest_salary = 0.0
lowest_salary = 0.0
highest_name = ""
lowest_name = ""

name = input("Enter the employee name (or 'fim' to stop): ")

while name != "fim":
    salary = float(input(f"Enter the salary of {name}: "))

    total_salaries = total_salaries + salary
    employee_count = employee_count + 1

    if employee_count == 1:
        highest_salary = salary
        highest_name = name
        lowest_salary = salary
        lowest_name = name
    elif salary > highest_salary:
        highest_salary = salary
        highest_name = name
    elif salary < lowest_salary:
        lowest_salary = salary
        lowest_name = name
    else:
        total_salaries = total_salaries

    name = input("\nEnter the employee name (or 'fim' to stop): ")

if employee_count > 0:
    average_salary = total_salaries / employee_count
    print(f"\nAverage salary: {average_salary}")
    print(f"Highest salary: {highest_name} with {highest_salary}")
    print(f"Lowest salary: {lowest_name} with {lowest_salary}")
else:
    print("\nNo employees were entered")