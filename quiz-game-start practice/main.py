# TODO 1. Import Question.
# TODO 2. Import question_data.
# TODO 3. Create an empty question_bank list.
# TODO 4. Loop through question_data.
# TODO 5. Create a Question object for each question.
# TODO 6. Add each object to question_bank.
# TODO 7. Print question_bank to verify the objects.

# TODO 1. Create a QuizBrain object.
# TODO 2. Continue asking questions while there are questions remaining.
# TODO 3. Display the final score.
# TODO 4. Display a completion message.
from question_model import Question
from data import question_data

question_bank = []
for question in question_data:
    # print(question)
    new_question = Question(q_text=question["text"],q_answer=question["answer"])
    question_bank.append(new_question)
# print(question_bank)

from quiz_brain import QuizBrain
quiz_brain = QuizBrain(question_bank)
while quiz_brain.still_has_questions():
    quiz_brain.next_question()
    print("\n")
print("The Quiz Has be Completed 😊")
print(f"Your Final Score is {quiz_brain.score}/{quiz_brain.question_number}")