# Exercise 05 - Triangle Classification

side_a = float(input("Enter the first side: "))
side_b = float(input("Enter the second side: "))
side_c = float(input("Enter the third side: "))

if side_a < side_b + side_c and side_b < side_a + side_c and side_c < side_a + side_b:
    
    if side_a == side_b and side_b == side_c:
        print("Equilateral triangle.")

    elif side_a == side_b or side_a == side_c or side_b == side_c:
        print("Isosceles triangle.")

    else:
        print("Scalene triangle.")

else:
    print("The given values cannot form a triangle.")