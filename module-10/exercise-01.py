# Exercise 01 - Product Registration

products = []

count = 1

# Read the product names
while count <= 5:

    product = input("Enter the product name: ")

    products.append(product)

    count = count + 1

# Display the registered products
print("\nRegistered Products")

index = 0

while index < len(products):

    print(products[index])

    index = index + 1