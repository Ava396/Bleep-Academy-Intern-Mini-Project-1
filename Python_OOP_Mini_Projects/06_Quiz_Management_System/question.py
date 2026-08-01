from abc import ABC, abstractmethod


class Question(ABC):

    def __init__(self, question_id, question_text):
        self._question_id = question_id
        self._question_text = question_text

    def get_question_id(self):
        return self._question_id

    def get_question_text(self):
        return self._question_text

    def set_question_text(self, question_text):
        self._question_text = question_text

    @abstractmethod
    def display_question(self):
        pass