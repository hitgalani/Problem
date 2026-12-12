import json
import random
from pathlib import Path

json_file = Path(__file__).with_name("multiplication_tables.json")

try:
    with open(json_file, "r", encoding="utf-8") as file:
        data = json.load(file)
except FileNotFoundError:
    print("ERROR: multiplication_tables.json is missing.")
    input("Press Enter to close...")
    raise SystemExit

questions = []
for table, rows in data["tables"].items():
    for row in rows:
        questions.append({
            "table": int(table),
            "multiplier": row["multiplier"],
            "answer": row["answer"]
        })

random.shuffle(questions)

print("\n=== RANDOM MULTIPLICATION TABLE QUIZ (1 to 10) ===")
print("Answer quickly. Type a number, then press Enter.")
print("Type Q to quit.\n")

while True:
    try:
        total_questions = int(input("How many questions? (1-100): "))
        if 1 <= total_questions <= 100:
            break
        print("Please enter a number from 1 to 100.")
    except ValueError:
        print("Please enter a whole number.")

questions = questions[:total_questions]
score = 0
wrong_answers = []

for number, question in enumerate(questions, start=1):
    table = question["table"]
    multiplier = question["multiplier"]
    correct_answer = question["answer"]

    while True:
        user_input = input(f"Q{number}/{total_questions}: {table} x {multiplier} = ").strip()
        if user_input.lower() == "q":
            print("\nQuiz stopped by you.")
            total_questions = number - 1
            break
        try:
            user_answer = int(user_input)
            break
        except ValueError:
            print("Please type a number (or Q to quit).")

    if user_input.lower() == "q":
        break

    if user_answer == correct_answer:
        score += 1
        print("Correct! ✓\n")
    else:
        print(f"Wrong! ✗ Correct answer: {correct_answer}\n")
        wrong_answers.append({
            "question": f"{table} x {multiplier}",
            "your_answer": user_answer,
            "correct_answer": correct_answer
        })

percentage = score / total_questions * 100 if total_questions > 0 else 0

print("\n========== YOUR RESULT ==========")
print(f"Score: {score}/{total_questions}")
print(f"Accuracy: {percentage:.1f}%")

if percentage == 100:
    print("Excellent! All answers are correct!")
elif percentage >= 80:
    print("Great job! Keep practicing.")
elif percentage >= 50:
    print("Good effort. Practice the wrong answers.")
else:
    print("Keep learning. You will improve with practice.")

if wrong_answers:
    print("\n--- WRONG ANSWERS (Review) ---")
    for item in wrong_answers:
        print(f"{item['question']} | Your answer: {item['your_answer']} | Correct answer: {item['correct_answer']}")
else:
    print("\nNo wrong answers. Perfect!")

input("\nPress Enter to close...")
