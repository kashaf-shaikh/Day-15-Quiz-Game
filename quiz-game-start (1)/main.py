from question_model import Question
from data import question_data
from quiz_brain import QuizBrain

question_bank = []

for quiz in question_data:
    new_q = Question(q_text = quiz["text"],q_answer = quiz["answer"])
    question_bank.append(new_q)

quiz = QuizBrain(q_list = question_bank)
while quiz.still_has_question():
    quiz.next_question()
print(f"You've completed the quiz")
print(f"Your final score was : {quiz.score}/{quiz.question_number}")