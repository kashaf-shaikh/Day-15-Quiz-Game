# Day 17 – Quiz Game

## Overview

This is a simple True or False Quiz Game built using Python and Object-Oriented Programming (OOP).

The game asks the user a series of general knowledge questions. The user answers each question with `True` or `False`, and the program checks the answer, updates the score, and displays the correct answer.

At the end, the game displays the user's final score.

## Features

- Contains 12 True or False questions.
- Accepts answers without case sensitivity (`True`, `TRUE`, or `true`).
- Checks answers automatically.
- Tracks the user's score.
- Displays the correct answer after every question.
- Shows the final score when the quiz is completed.

## Project Structure

```text
Day-15-Quiz-Game/
│
├── main.py
├── data.py
├── question_model.py
└── quiz_brain.py
```

## How the Project Works

The project is divided into four Python files to keep the code organized and easy to understand.

### 1. main.py

This is the main file that runs the quiz.

- Imports the `Question` class, question data, and `QuizBrain` class.
- Creates a question bank by converting dictionaries into Question objects.
- Creates a QuizBrain object.
- Runs the quiz while questions are available.
- Displays the final score after the quiz ends.

### 2. data.py

This file stores the quiz questions.

- Contains a list of dictionaries.
- Each dictionary stores a question (`text`) and its correct answer (`answer`).
- Keeps question data separate from the game logic.

### 3. question_model.py

This file contains the `Question` class.

- Uses a constructor (`__init__`) to initialize each question.
- Stores the question text and its correct answer.
- Creates individual Question objects from the supplied data.

### 4. quiz_brain.py

This file contains the `QuizBrain` class, which controls the quiz.

It includes the following methods:

| Method | Purpose |
|---|---|
| `still_has_question()` | Checks whether more questions are available. |
| `next_question()` | Displays the next question and accepts the user's answer. |
| `check_answer()` | Checks the answer, updates the score, and displays feedback. |

The class also keeps track of the current question number, question list, and user's score.

## Sample Output

```text
Q.1 A slug's blood is green.(True/False)?: true
You got it right!
The correct answer was :True
Your Current Score is : 1/1

...

You've completed the quiz
Your final score was : 1/12
```

*Illustrative output showing the first question and the final result.*

## Python Concepts Used

- Object-Oriented Programming (OOP)
- Classes and Objects
- Constructors (`__init__`)
- Instance Attributes
- Lists and Dictionaries
- For Loops
- While Loops
- Conditional Statements
- Functions and Methods
- Modules and Imports
- String Methods (`lower()`)
- List Length (`len()`)

## Technologies Used

- Python 3
- VS Code

No external Python libraries are required.

## How to Run

1. Clone this repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd Day-15-Quiz-Game
```

3. Run the main file:

```bash
python main.py
```

4. Answer each question using `True` or `False`.

## What I Learned

Through this project, I learned how to divide a Python program into multiple files and use classes and objects to organize its functionality.

I also understood how to manage quiz questions, track scores, and use different methods to control the flow of a program.

---

**Day 15 of 100 Days of Code – Python Bootcamp**
