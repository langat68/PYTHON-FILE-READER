# Simple Quiz App

# load questions from file
with open("questions.txt", "r") as f:
    questions = [line.strip().split("|") for line in f]

score = 0

# ask questions in terminal
for q, a in questions:
    print(q)
    user = input("Your answer: ")

    if user.strip().lower() == a.lower():
        print("✅ Correct!\n")
        score += 1
    else:
        print(f"❌ Wrong! Correct answer: {a}\n")

print(f"🎯 Your score: {score}/{len(questions)}")
