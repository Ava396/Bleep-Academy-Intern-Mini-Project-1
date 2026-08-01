from abc import ABC, abstractmethod


class Course(ABC):

    def __init__(self, course_id, course_name):
        self._course_id = course_id
        self._course_name = course_name

    def get_course_id(self):
        return self._course_id

    def get_course_name(self):
        return self._course_name

    def set_course_name(self, name):
        self._course_name = name

    @abstractmethod
    def display_details(self):
        pass