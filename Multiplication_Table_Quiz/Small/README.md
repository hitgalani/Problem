# Multiplication Table Quiz

**Multiplication_Table_Quiz** is a small Python program that helps you practice multiplication tables from 1 to 10. It gives you questions in a random order, checks your answers, and shows your score.

## Why I Created This Project

I created this project to make multiplication practice simple and easy to repeat. Regular practice can help me remember multiplication facts, answer more quickly, and make fewer mistakes. Building the quiz also gives me practice with Python.

## Project Files

The project uses two files in the same folder:

```text
random_table_quiz.py
multiplication_tables.json
```

### `random_table_quiz.py`

This is the main program. It:

- Loads the multiplication data from the JSON file.
- Shuffles the questions into a random order.
- Asks how many questions to use.
- Checks each answer and keeps score.
- Shows the accuracy and answers to review.
- Lets me type `Q` to stop the quiz.

### `multiplication_tables.json`

This file stores the multiplication facts. It has tables from 1 to 10, with multipliers from 1 to 10. Each fact stores the multiplier and its answer.

For example, part of the file looks like this:

```json
{
  "tables": {
    "7": [
      {
        "multiplier": 8,
        "answer": 56
      }
    ]
  }
}
```

The program uses this data to ask questions such as `7 x 8`.

## Features

- Random order for questions
- A choice of 1 to 100 questions
- No repeated questions in one quiz
- Feedback after each answer
- A final score and accuracy percentage
- A list of wrong answers to review
- Input checks for the question count and answers
- Type `Q` at a question to stop early

## How to Run the Quiz

You need Python 3. No extra Python packages are needed.

1. Save `random_table_quiz.py` and `multiplication_tables.json` in the same folder.
2. Open a terminal or command prompt in that folder.
3. Run:

```bash
python random_table_quiz.py
```

If your computer uses `python3`, run:

```bash
python3 random_table_quiz.py
```

Enter how many questions you want, from 1 to 100. Type each answer and press Enter. Type `Q` when you want to stop.

## Small Example

```text
How many questions? (1-100): 2
Q1/2: 7 x 8 = 56
Correct!

Q2/2: 4 x 6 = 22
Wrong! Correct answer: 24
```

At the end, the quiz shows the score, accuracy, and any wrong answers to review.

## How It Helps Me Learn

### Speed

The questions appear in a random order, so I practice recalling facts instead of relying on the same sequence each time. Repeating the quiz can help me answer more quickly. The program does not time my answers.

### Accuracy

The quiz checks each answer right away and shows the correct answer when I make a mistake. The final accuracy percentage and wrong-answer list help me see what to practice.

### Memory

Practicing the facts again and reviewing mistakes can help me remember multiplication answers more easily.

### Python Programming

This project gives me practice using:

- Variables, lists, and dictionaries
- Loops and conditions
- Functions from Python's `random` and `json` modules
- User input and error checking
- Reading a file with `pathlib`
- Counting scores and calculating a percentage

## Practice Tips

- Start with a small number of questions.
- Focus on correct answers first, then try to answer faster.
- Review the wrong answers at the end.
- Try again later and see whether your score improves.