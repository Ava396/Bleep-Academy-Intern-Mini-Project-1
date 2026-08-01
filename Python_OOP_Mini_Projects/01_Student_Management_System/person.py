from abc import ABC, abstractmethod


class Person(ABC):
    def __init__(self, student_id, name):
        self._student_id = student_id
        self._name = name

    # Getters
    def get_student_id(self):
        return self._student_id

    def get_name(self):
        return self._name

    # Setters
    def set_name(self, name):
        self._name = name

    @abstractmethod
    def display_details(self):
        pass