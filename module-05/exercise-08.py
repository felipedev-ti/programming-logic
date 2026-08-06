# Exercise 08 - Job Candidates Aptitude Test

question_value = float(input("Enter the value of each question: "))

name = ""
correct_answers = 0
score = 0.0
total_scores = 0.0
highest_score = 0.0
count = 1

while count <= 5:
    name = input(f"\nEnter the name of candidate {count}: ")
    correct_answers = int(input(f"Enter the number of correct answers of candidate {count}: "))

    score = correct_answers * question_value
    print(f"Candidate {name} scored {score}")

    total_scores = total_scores + score

    if count == 1:
        highest_score = score
    elif score > highest_score:
        highest_score = score
    else:
        highest_score = highest_score

    count = count + 1

average_score = total_scores / 5

print(f"\nThe average score of the candidates is {average_score}")
print(f"The highest score is {highest_score}")