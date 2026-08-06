# Additional Exercise 06 - Salary and Late Bills

salary = float(input("Enter the salary: "))
bill1 = float(input("Enter the value of the first bill: "))
bill2 = float(input("Enter the value of the second bill: "))

bill1_payment = bill1 * 1.02
bill2_payment = bill2 * 1.02

remaining_salary = salary - bill1_payment - bill2_payment

print("First bill payment: $ {:.2f}".format(bill1_payment))
print("Second bill payment: $ {:.2f}".format(bill2_payment))
print("Remaining salary: $ {:.2f}".format(remaining_salary))