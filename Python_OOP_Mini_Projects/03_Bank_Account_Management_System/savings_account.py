from account import Account


class SavingsAccount(Account):

    def __init__(self, account_number, holder_name, balance=0):
        super().__init__(account_number, holder_name, balance)
        self.__transactions = []

    def deposit(self, amount):
        self._balance += amount
        self.__transactions.append(f"Deposited ₹{amount}")

    def withdraw(self, amount):
        if amount <= self._balance:
            self._balance -= amount
            self.__transactions.append(f"Withdrawn ₹{amount}")
            return True
        return False

    def get_transactions(self):
        return self.__transactions

    def display_details(self):
        print("-" * 45)
        print(f"Account No : {self.get_account_number()}")
        print(f"Holder     : {self.get_holder_name()}")
        print(f"Balance    : ₹{self.get_balance():.2f}")
        print("-" * 45)