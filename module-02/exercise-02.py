# Exercise 02 - Square or Rectangle

side1 = float(input("Enter the first side: "))
side2 = float(input("Enter the second side: "))

if side1 == side2:
    print("The figure is a perfect square.")
else:
    print("The figure is a rectangle.")
    print("The other sides measure:", side1, "and", side2)