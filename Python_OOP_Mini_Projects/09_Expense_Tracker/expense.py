from abc import ABC, abstractmethod


class Expense(ABC):

    def __init__(self, expense_id, category):
        self._expense_id = expense_id
        self._category = category

    def get_expense_id(self):
        return self._expense_id

    def get_category(self):
        return self._category

    def set_category(self, category):
        self._category = category

    @abstractmethod
    def display_details(self):
        pass