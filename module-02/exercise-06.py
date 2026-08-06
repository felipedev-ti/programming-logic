# Exercise 06 - Fuel Discount

liters = float(input("Enter the number of liters: "))
fuel_type = input("Enter the fuel type (A/G): ")

if fuel_type == "A":
    price = liters * 5.00

    if liters >= 20 and liters <= 30:
        price = price - (price * 0.05)
    elif liters > 30:
        price = price - (price * 0.10)

elif fuel_type == "G":
    price = liters * 7.00

    if liters >= 20 and liters <= 30:
        price = price - (price * 0.05)
    elif liters > 30:
        price = price - (price * 0.10)

else:
    print("Invalid fuel type.")

print("Amount to pay: $ {:.2f}".format(price))