# Exercise 05 - Wine Inventory

count = 1
white_wine = 0
red_wine = 0
rose_wine = 0

while count <= 50:

    wine_type = input("Enter the wine type (B/T/R): ")

    if wine_type == "B":
        white_wine = white_wine + 1

    elif wine_type == "T":
        red_wine = red_wine + 1

    elif wine_type == "R":
        rose_wine = rose_wine + 1

    count = count + 1

white_percentage = (white_wine / 50) * 100
red_percentage = (red_wine / 50) * 100
rose_percentage = (rose_wine / 50) * 100

print("White wine percentage:", white_percentage)
print("Red wine percentage:", red_percentage)
print("Rosé wine percentage:", rose_percentage)