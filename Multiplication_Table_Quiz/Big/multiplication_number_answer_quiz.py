import csv
import random
from pathlib import Path

# Numeric-answer multiplication quiz using training_dataMUL.csv
CSV_FILE = Path(__file__).with_name("training_dataMUL.csv")


def load_questions():
    if not CSV_FILE.exists():
        print(f"ERROR: {CSV_FILE.name} not found.")
        print("Keep the CSV file beside this Python program.")
        input("Press Enter to close...")
        raise SystemExit

    questions = []
    with open(CSV_FILE, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        required_columns = {"Value1", "Value2", "Result"}
        if not reader.fieldnames or not required_columns.issubset(reader.fieldnames):
            print("ERROR: CSV columns must be Value1, Value2, Result.")
            input("Press Enter to close...")
            raise SystemExit

        for row in reader:
            try:
                a = int(row["Value1"])
                b = int(row["Value2"])
                result = int(row["Result"])
                questions.append({"a": a, "b": b, "answer": result})
            except (ValueError, TypeError):
                continue

    if not questions:
        print("No valid questions found in the CSV.")
        input("Press Enter to close...")
        raise SystemExit

    return questions


def main():
    questions = load_questions()
    random.shuffle(questions)

    print("\n===== MULTIPLICATION NUMBER QUIZ =====")
    print(f"Loaded {len(questions)} questions from the CSV.")
    print("Type the numeric answer (not T/F). Type Q to quit.\n")

    while True:
        try:
            count = int(input(f"How many questions? (1-{len(questions)}): "))
            if 1 <= count <= len(questions):
                break
            print(f"Choose a number from 1 to {len(questions)}.")
        except ValueError:
            print("Please enter a whole number.")

    chosen = questions[:count]
    score = 0
    wrong = []

    for index, question in enumerate(chosen, start=1):
        a = question["a"]
        b = question["b"]
        correct = question["answer"]

        while True:
            user_input = input(f"Q{index}/{count}: {a} x {b} = ").strip()
            if user_input.lower() == "q":
                count = index - 1
                print("\nQuiz stopped.")
                break
            try:
                user_answer = int(user_input)
                break
            except ValueError:
                print("Please enter a number, or Q to quit.")

        if user_input.lower() == "q":
            break

        if user_answer == correct:
            score += 1
            print("Correct! ✓\n")
        else:
            print(f"Wrong! ✗ Correct answer: {correct}\n")
            wrong.append({
                "question": f"{a} x {b}",
                "your_answer": user_answer,
                "correct_answer": correct
            })

    accuracy = (score / count * 100) if count > 0 else 0

    print("\n========== FINAL SCORE ==========")
    print(f"Score: {score}/{count}")
    print(f"Accuracy: {accuracy:.1f}%")

    if count and score == count:
        print("Perfect score! Excellent! 🎉")
    elif accuracy >= 80:
        print("Great job! Keep practicing.")
    elif accuracy >= 50:
        print("Good effort. Review your mistakes.")
    else:
        print("Keep practicing. You will get better.")

    if wrong:
        print("\n========== WRONG ANSWERS ==========")
        for i, item in enumerate(wrong, start=1):
            print(f"{i}. {item['question']}")
            print(f"   Your answer: {item['your_answer']}")
            print(f"   Correct answer: {item['correct_answer']}")
    else:
        print("\nAll answers correct! No mistakes.")

    input("\nPress Enter to close...")


if __name__ == "__main__":
    main()
