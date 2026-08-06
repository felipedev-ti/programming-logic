# Exercise 05 - "Açaí" Order

size = input("Enter the size (P/M/G): ")
milk_powder = input("Add milk powder? (S/N): ")
condensed_milk = input("Add condensed milk? (S/N): ")
peanuts = input("Add peanuts? (S/N): ")
cherry = input("Add cherry? (S/N): ")

if size == "P":
    total = 10.00

elif size == "M":
    total = 15.00

else:
    total = 20.00

if milk_powder == "S":
    total = total + 2.00

if condensed_milk == "S":
    total = total + 1.50

if peanuts == "S":
    total = total + 2.30

if cherry == "S":
    total = total + 3.00

print("Total price: $ {:.2f}".format(total))