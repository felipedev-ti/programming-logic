# Exercise 07 - Access Control

authorized_names = []

count = 1

# Read the authorized names
while count <= 4:

    name = input("Enter an authorized name: ")

    authorized_names.append(name)

    count = count + 1

# Search for a name
search_name = input("Enter a name to check: ")

index = 0
found = False

while index < len(authorized_names):

    if authorized_names[index] == search_name:
        found = True

    index = index + 1

if found == True:
    print("Access granted.")

else:
    print("Access denied.")