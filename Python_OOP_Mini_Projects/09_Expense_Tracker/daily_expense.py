from expense import Expense


class DailyExpense(Expense):

    def __init__(self, expense_id, category, amount, date):
        super().__init__(expense_id, category)
        self.__amount = float(amount)
        self.__date = date

    def get_amount(self):
        return self.__amount

    def get_date(self):
        return self.__date

    def set_amount(self, amount):
        self.__amount = float(amount)

    def set_date(self, date):
        self.__date = date

    def display_details(self):
        print("-" * 45)
        print(f"Expense ID : {self.get_expense_id()}")
        print(f"Category   : {self.get_category()}")
        print(f"Amount     : ₹{self.__amount:.2f}")
        print(f"Date       : {self.__date}")
        print("-" * 45)