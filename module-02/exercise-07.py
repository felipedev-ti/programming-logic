# Exercise 07 - Water Bill

customer_type = input("Enter the customer type (R/C/I): ")
water_consumption = float(input("Enter the water consumption (m³): "))

if customer_type == "R":
    total = 5.00 + (water_consumption * 0.05)

elif customer_type == "C":
    if water_consumption <= 80:
        total = 500.00
    else:
        total = 500.00 + ((water_consumption - 80) * 0.25)

elif customer_type == "I":
    if water_consumption <= 100:
        total = 800.00
    else:
        total = 800.00 + ((water_consumption - 100) * 0.04)

else:
    print("Invalid customer type.")

print("Water bill: $ {:.2f}".format(total))