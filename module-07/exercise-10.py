# Exercise 10 - Answer Key Comparison

G = []
R = []

count = 1

print("Enter the answer key (G):")
while count <= 10:
    answer = input(f"Answer for question {count - 1}: ")
    G.append(answer)
    count = count + 1

count = 1
print("\nEnter the student's answers (R):")
while count <= 10:
    answer = input(f"Answer for question {count - 1}: ")
    R.append(answer)
    count = count + 1

correct_count = 0
index = 0

print("\nQuestions the student got wrong:")
while index < len(G):
    if G[index] == R[index]:
        correct_count = correct_count + 1
    else:
        print(index)
    index = index + 1

if correct_count >= 6:
    print(f"\nThe student was approved with {correct_count} correct answers")
else:
    print(f"\nThe student was not approved with only {correct_count} correct answers")