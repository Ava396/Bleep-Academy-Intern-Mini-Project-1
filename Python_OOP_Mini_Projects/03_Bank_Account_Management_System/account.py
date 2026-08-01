from abc import ABC, abstractmethod


class Account(ABC):

    def __init__(self, account_number, holder_name, balance=0):
        self._account_number = account_number
        self._holder_name = holder_name
        self._balance = float(balance)

    # Getters
    def get_account_number(self):
        return self._account_number

    def get_holder_name(self):
        return self._holder_name

    def get_balance(self):
        return self._balance

    # Setter
    def set_holder_name(self, name):
        self._holder_name = name

    @abstractmethod
    def display_details(self):
        pass