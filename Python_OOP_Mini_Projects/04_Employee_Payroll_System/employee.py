from abc import ABC, abstractmethod


class Employee(ABC):

    def __init__(self, emp_id, name):
        self._emp_id = emp_id
        self._name = name

    def get_emp_id(self):
        return self._emp_id

    def get_name(self):
        return self._name

    def set_name(self, name):
        self._name = name

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def display_details(self):
        pass