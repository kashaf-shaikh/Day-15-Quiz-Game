# TODO 1. Create a Question class.
# TODO 2. Create an __init__() constructor.
# TODO 3. Initialise the question text.
# TODO 4. Initialise the question answer.
# TODO 5. Create a Question object to test your class.
# TODO 6. Print the object attributes to verify everything works.

class Question:
    def __init__(self,q_text,q_answer):
        self.q_text = q_text
        self.q_answer = q_answer

# question = Question("what's your name?","kashaf")
# print(question.q_text)
# print(question.q_answer)