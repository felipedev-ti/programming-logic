# Exercise 04 - Weekly Sales Analysis

sales = [200, 450, 700, 100, 300]

index = 0

highest_sale = sales[0]
lowest_sale = sales[0]
total_sales = 0

while index < len(sales):

    if sales[index] > highest_sale:
        highest_sale = sales[index]

    if sales[index] < lowest_sale:
        lowest_sale = sales[index]

    total_sales = total_sales + sales[index]

    index = index + 1

print("Highest sale:", highest_sale)
print("Lowest sale:", lowest_sale)
print("Total sales:", total_sales)