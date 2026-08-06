# Exercise 04 - Dance Performance Survey

people = int(input("Enter the number of people: "))

count = 1
liked = 0
did_not_like = 0

while count <= people:

    answer = input("Did you like the performance? (yes/no): ")

    if answer == "yes":
        liked = liked + 1
    else:
        did_not_like = did_not_like + 1

    count = count + 1

if liked > did_not_like:
    print("Most people liked the performance.")

elif did_not_like > liked:
    print("Most people did not like the performance.")

else:
    print("It was a tie.")