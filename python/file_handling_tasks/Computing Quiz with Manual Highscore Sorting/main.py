quiz_file = "quiz.txt"
scores_file = "highscores.txt"

questions = []
answers = []
total = 0

name = input("Enter your name: ")

with open(quiz_file, "r") as f:
    lines = f.readlines()
for i in range(len(lines)):
    lines[i] = lines[i].strip()
for i in range(len(lines)):
    temp = lines[i].split(",")
    questions.append(temp[0])
    answers.append(temp[1])

for i in range(len(questions)):
    user_answer = input(f"What is {questions[i]}? ")
    if user_answer.strip().lower() == answers[i].lower():
        print("Correct!")
        total += 1
    else:
        print("Incorrect")

print(f"Score: {total}/{len(questions)}")

highscores = []
with open(scores_file, "r") as f:
    lines = f.readlines()
for i in range(len(lines)):
    lines[i] = lines[i].strip()
for i in range(len(lines)):
    temp = lines[i].split(",")
    highscores.append((temp[0], int(temp[1])))

position = 1
for _, score in highscores:
    if total <= score:
        position += 1

print(f"You would place {position} on the highscore list.")