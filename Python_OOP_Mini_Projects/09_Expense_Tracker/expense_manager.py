from daily_expense import DailyExpense


class ExpenseManager:

    def __init__(self):
        self.expenses = []

    def add_expense(self, expense):

        if self.search_expense(expense.get_expense_id()):
            print("Expense ID already exists.")
            return

        self.expenses.append(expense)
        print("Expense added successfully!")

    def search_expense(self, expense_id):

        for expense in self.expenses:
            if expense.get_expense_id() == expense_id:
                return expense

        return None

    def display_expenses(self):

        if not self.expenses:
            print("No expense records found.")
            return

        for expense in self.expenses:
            expense.display_details()

    def calculate_total(self):

        total = sum(expense.get_amount() for expense in self.expenses)

        print(f"\nTotal Expenses: ₹{total:.2f}")

    def delete_expense(self, expense_id):

        expense = self.search_expense(expense_id)

        if expense:
            self.expenses.remove(expense)
            print("Expense deleted successfully!")
        else:
            print("Expense not found.")