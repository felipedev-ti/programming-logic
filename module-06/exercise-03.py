# Exercise 03 - Factory Worker Payroll (Flag-Controlled Loop)

minimum_wage = float(input("Enter the minimum wage value: "))

worker_name = ""
pieces_made = 0
worker_class = ""
salary = 0.0

total_salaries = 0.0
worker_count = 0
highest_salary = 0.0

worker_name = input("\nEnter the worker name (or 'sair' to stop): ")

while worker_name != "sair":
    pieces_made = int(input(f"Enter the number of pieces made by {worker_name}: "))

    if pieces_made <= 100:
        worker_class = "A"
        salary = minimum_wage + (pieces_made * 2.00)
    else:
        worker_class = "B"
        salary = minimum_wage + (pieces_made * 2.50)

    print(f"Worker {worker_name} - Class {worker_class} - Salary: {salary}")

    total_salaries = total_salaries + salary
    worker_count = worker_count + 1

    if worker_count == 1:
        highest_salary = salary
    elif salary > highest_salary:
        highest_salary = salary
    else:
        highest_salary = highest_salary

    worker_name = input("\nEnter the worker name (or 'sair' to stop): ")

print(f"\nThe highest salary is {highest_salary}")
print(f"The total sum of all salaries is {total_salaries}")