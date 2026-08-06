# Exercise 08 - Drink Stand Order Total

drink_name = ""
quantity = 0

water_price = 2.00
soda_price = 3.00
juice_price = 4.00

water_total_qty = 0
soda_total_qty = 0
juice_total_qty = 0

total_bill = 0.0

drink_name = input("Enter the drink name (Água, Refrigerante, Suco, or 'sair' to stop): ")

while drink_name != "sair":
    quantity = int(input(f"Enter the quantity of {drink_name}: "))

    if drink_name == "Água":
        water_total_qty = water_total_qty + quantity
        total_bill = total_bill + (quantity * water_price)
    elif drink_name == "Refrigerante":
        soda_total_qty = soda_total_qty + quantity
        total_bill = total_bill + (quantity * soda_price)
    elif drink_name == "Suco":
        juice_total_qty = juice_total_qty + quantity
        total_bill = total_bill + (quantity * juice_price)
    else:
        print("Invalid drink name")

    drink_name = input("\nEnter the drink name (Água, Refrigerante, Suco, or 'sair' to stop): ")

print(f"\nTotal bill: {total_bill:.2f}")
print(f"Água ordered: {water_total_qty}")
print(f"Refrigerante ordered: {soda_total_qty}")
print(f"Suco ordered: {juice_total_qty}")