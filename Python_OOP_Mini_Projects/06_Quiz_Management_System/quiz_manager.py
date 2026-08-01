from mcq_question import MCQQuestion


class QuizManager:

    def __init__(self):
        self.questions = []

    def add_question(self, question):

        if self.search_question(question.get_question_id()):
            print("Question ID already exists.")
            return

        self.questions.append(question)
        print("Question added successfully!")

    def search_question(self, question_id):

        for question in self.questions:
            if question.get_question_id() == question_id:
                return question

        return None

    def display_questions(self):

        if not self.questions:
            print("No questions available.")
            return

        for question in self.questions:
            question.display_question()
            print()

    def start_quiz(self):

        if not self.questions:
            print("No questions available.")
            return

        score = 0

        for question in self.questions:

            question.display_question()

            answer = input("Your Answer (A/B/C/D): ").strip().upper()

            if answer == question.get_answer().upper():
                print("Correct!\n")
                score += 1
            else:
                print(f"Wrong! Correct Answer: {question.get_answer()}\n")

        print("=" * 35)
        print(f"Final Score: {score}/{len(self.questions)}")
        print("=" * 35)