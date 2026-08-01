from question import Question


class MCQQuestion(Question):

    def __init__(self, question_id, question_text, option1, option2, option3, option4, answer):
        super().__init__(question_id, question_text)
        self.__option1 = option1
        self.__option2 = option2
        self.__option3 = option3
        self.__option4 = option4
        self.__answer = answer

    def get_answer(self):
        return self.__answer

    def display_question(self):
        print("\nQuestion:", self.get_question_text())
        print("A.", self.__option1)
        print("B.", self.__option2)
        print("C.", self.__option3)
        print("D.", self.__option4)