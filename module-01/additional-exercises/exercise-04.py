# Additional Exercise 04 - Honey Bread Profit

quantity_sold = int(input("Enter the quantity of honey breads sold: "))
cost_price = float(input("Enter the cost price per unit: "))
selling_price = float(input("Enter the selling price per unit: "))

total_cost = quantity_sold * cost_price
total_revenue = quantity_sold * selling_price
profit = total_revenue - total_cost - 500

print("Profit: $ {:.2f}".format(profit))