# Exercise 02 - Employee Training

participants = []

count = 1

# Read the data of the participants
while count <= 50:

    name = input("Enter the employee's name: ")
    department = input("Enter the department: ")
    written_exam = float(input("Enter the written exam score: "))
    practical_exam = float(input("Enter the practical exam score: "))

    participants.append([name, department, written_exam, practical_exam])

    count = count + 1

# Print all participants
print("\nParticipants:")

index = 0

while index < len(participants):

    print(participants[index])

    index = index + 1

# Print approved participants
print("\nApproved participants:")

index = 0

while index < len(participants):

    final_score = participants[index][2] + participants[index][3]

    if final_score >= 7.0:
        print(participants[index][0])

    index = index + 1

# Search participants by department
search_department = input("\nEnter a department: ")

print("Employees from the selected department:")

index = 0

while index < len(participants):

    if participants[index][1] == search_department:
        print(participants[index][0])

    index = index + 1