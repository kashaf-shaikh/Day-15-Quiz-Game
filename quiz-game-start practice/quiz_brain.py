# TODO 1. Create a QuizBrain class.
# TODO 2. Create an __init__() constructor.
# TODO 3. Store the question list.
# TODO 4. Create a question_number variable.
# TODO 5. Set question_number to 0.
# TODO 6. Create a next_question() method.
# TODO 7. Display the current question.
# TODO 8. Ask the user for an answer.
# TODO 9. Move to the next question.

# TODO 1. Create a check_answer() method.
# TODO 2. Compare the user's answer with the correct answer.
# TODO 3. Create a score variable.
# TODO 4. Increase the score when the answer is correct.
# TODO 5. Display whether the answer was correct.
# TODO 6. Display the current score.
# TODO 7. Create a still_has_questions() method.
# TODO 8. Return whether there are questions remaining.
class QuizBrain:

    def __init__(self,q_list):
        self.score = 0
        self.question_list = q_list
        self.question_number = 0

#Q.1 A slug's blood is green..(True/False)?:
    def next_question(self):
        current_question = self.question_list[self.question_number]
        self.question_number += 1
        user_answer = input(f"Q.{self.question_number} {current_question.q_text}..(True/False)?")
        self.check_answer(user_choice=user_answer,correct_answer=current_question.q_answer)

    def check_answer(self,user_choice,correct_answer):
        if user_choice.lower() == correct_answer.lower():
            self.score += 1
            print("You Got it right!")
        else:
            print("❌ Wrong answer!")
        print(f"The correct answer was :{correct_answer}")
        print(f"Your Current Score is {self.score}/{self.question_number}")

    def still_has_questions(self):
        return self.question_number < len(self.question_list)




