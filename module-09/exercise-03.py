# Exercise 03 - School Library

loans = []

continue_option = "S"

# Read the loan records
while continue_option == "S":

    title = input("Enter the book title: ")
    student = input("Enter the student's name: ")
    days = int(input("Enter the number of borrowed days: "))

    loans.append([title, student, days])

    continue_option = input("Do you want to add another loan? (S/N): ")

# Print all loan records
print("\nLoan Records")

index = 0

while index < len(loans):

    print(loans[index])

    index = index + 1

# Calculate and display the fine for each loan
print("\nFines")

index = 0
fine_count = 0

while index < len(loans):

    if loans[index][2] > 14:

        fine = (loans[index][2] - 14) * 0.50
        fine_count = fine_count + 1

    else:

        fine = 0

    print(loans[index][0], "- Fine: $ {:.2f}".format(fine))

    index = index + 1

# Find the longest loan
longest_days = loans[0][2]

index = 1

while index < len(loans):

    if loans[index][2] > longest_days:
        longest_days = loans[index][2]

    index = index + 1

# Display the book(s) with the longest loan
print("\nBook(s) borrowed for the longest time:")

index = 0

while index < len(loans):

    if loans[index][2] == longest_days:
        print(loans[index][0])

    index = index + 1

print("\nNumber of loans with a fine:", fine_count)