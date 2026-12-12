import csv
import random
from pathlib import Path

# ==========================================================
# Multiplication True / False Quiz
# Reads questions from training_dataMUL.csv
# CSV columns required: Value1, Value2, Result
# ==========================================================

CSV_FILE = Path(__file__).with_name("training_dataMUL.csv")


def load_data():
    """Load rows from the CSV file and verify required columns."""
    if not CSV_FILE.exists():
        print(f"ERROR: Cannot find file: {CSV_FILE.name}")
        print("Keep training_dataMUL.csv in the same folder as this Python file.")
        input("\nPress Enter to close...")
        raise SystemExit

    rows = []
    try:
        with open(CSV_FILE, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)
            required = {"Value1", "Value2", "Result"}

            if not reader.fieldnames or not required.issubset(set(reader.fieldnames)):
                print("ERROR: CSV must have these columns: Value1, Value2, Result")
                input("\nPress Enter to close...")
                raise SystemExit

            for line_number, row in enumerate(reader, start=2):
                try:
                    a = int(row["Value1"])
                    b = int(row["Value2"])
                    result = int(row["Result"])
                    rows.append((a, b, result))
                except (ValueError, TypeError):
                    print(f"Skipping invalid data at CSV line {line_number}.")
    except OSError as error:
        print(f"ERROR reading CSV: {error}")
        input("\nPress Enter to close...")
        raise SystemExit

    if not rows:
        print("ERROR: No valid data rows found in the CSV.")
        input("\nPress Enter to close...")
        raise SystemExit

    return rows


def make_question(row):
    """Randomly create a True or False statement from one CSV row."""
    a, b, correct_result = row
    is_true_statement = random.choice([True, False])

    if is_true_statement:
        shown_result = correct_result
    else:
        # Create a false answer that is guaranteed not to equal the product.
        offset = random.choice([-10, -5, -3, -2, -1, 1, 2, 3, 5, 10])
        shown_result = correct_result + offset
        while shown_result == correct_result:
            shown_result += 1

    return {
        "a": a,
        "b": b,
        "shown_result": shown_result,
        "correct_result": correct_result,
        "answer": "T" if shown_result == correct_result else "F"
    }


def main():
    rows = load_data()
    random.shuffle(rows)

    print("\n======================================")
    print(" MULTIPLICATION TRUE / FALSE QUIZ")
    print("======================================")
    print(f"Loaded {len(rows)} rows from {CSV_FILE.name}.")
    print("For each question, type T for True or F for False.")
    print("Type Q to quit early.\n")

    while True:
        try:
            total = int(input(f"How many questions? (1-{len(rows)}): "))
            if 1 <= total <= len(rows):
                break
            print(f"Please enter a number from 1 to {len(rows)}.")
        except ValueError:
            print("Please enter a whole number.")

    selected_rows = rows[:total]
    score = 0
    wrong_answers = []

    for index, row in enumerate(selected_rows, start=1):
        question = make_question(row)
        print(f"Q{index}/{total}: {question['a']} x {question['b']} = "
              f"{question['shown_result']}")

        while True:
            user_answer = input("Your answer (T/F): ").strip().upper()
            if user_answer in ("T", "TRUE"):
                user_answer = "T"
                break
            if user_answer in ("F", "FALSE"):
                user_answer = "F"
                break
            if user_answer == "Q":
                print("\nQuiz stopped.")
                total = index - 1
                break
            print("Please type T, F, or Q.")

        if user_answer == "Q":
            break

        if user_answer == question["answer"]:
            score += 1
            print("Correct! ✓\n")
        else:
            correct_tf = "TRUE" if question["answer"] == "T" else "FALSE"
            print(f"Incorrect! ✗ Correct choice: {correct_tf}")
            print(f"Correct multiplication: {question['a']} x {question['b']} "
                  f"= {question['correct_result']}\n")
            wrong_answers.append({
                "question": f"{question['a']} x {question['b']} = "
                           f"{question['shown_result']}",
                "your_answer": user_answer,
                "correct_choice": correct_tf,
                "correct_result": question["correct_result"]
            })

    percentage = (score / total * 100) if total > 0 else 0

    print("\n======================================")
    print("              FINAL SCORE")
    print("======================================")
    print(f"Score: {score}/{total}")
    print(f"Accuracy: {percentage:.1f}%")

    if total and score == total:
        print("Excellent! Perfect score! 🎉")
    elif percentage >= 80:
        print("Great work! Keep practicing.")
    elif percentage >= 50:
        print("Good effort. Review the wrong answers below.")
    else:
        print("Keep practicing. You can improve!")

    if wrong_answers:
        print("\n----------- WRONG ANSWERS ------------")
        for number, item in enumerate(wrong_answers, start=1):
            print(f"{number}. {item['question']}")
            print(f"   Your answer: {item['your_answer']}")
            print(f"   Correct choice: {item['correct_choice']}")
            print(f"   Correct product: {item['correct_result']}")
    else:
        print("\nNo mistakes in this quiz. Well done!")

    input("\nPress Enter to close...")


if __name__ == "__main__":
    main()
