# Additional Exercise 05 - Milk Calculation

children_room1 = int(input("Enter the number of children in room 1: "))
children_room2 = int(input("Enter the number of children in room 2: "))
children_room3 = int(input("Enter the number of children in room 3: "))

total_children = children_room1 + children_room2 + children_room3

liters = total_children // 4

if total_children % 4 != 0:
    liters = liters + 1

cost = liters * 3.50

print("Total children:", total_children)
print("Liters of milk:", liters)
print("Cost: $ {:.2f}".format(cost))