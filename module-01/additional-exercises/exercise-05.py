# Additional Exercise 05 - Employee Salary

employee_number = int(input("Enter the employee number: "))
worked_hours = int(input("Enter the number of worked hours: "))
hourly_wage = float(input("Enter the hourly wage: "))

salary = worked_hours * hourly_wage

print("Employee Number =", employee_number)
print("Salary = $ {:.2f}".format(salary))