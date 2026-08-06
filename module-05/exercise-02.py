# Exercise 02 - Sculpture Profit

count = 1
total_profit = 0

while count <= 5:

    purchase_price = float(input("Enter the purchase price: "))
    selling_price = float(input("Enter the selling price: "))

    profit = selling_price - purchase_price

    print("Profit: $ {:.2f}".format(profit))

    total_profit = total_profit + profit

    count = count + 1

average_profit = total_profit / 5

print("Average profit: $ {:.2f}".format(average_profit))