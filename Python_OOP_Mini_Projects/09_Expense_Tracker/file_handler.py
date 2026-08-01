import csv
import os
from daily_expense import DailyExpense


class FileHandler:

    FILE_NAME = "expenses.csv"

    @staticmethod
    def save_expenses(expenses):

        try:

            with open(FileHandler.FILE_NAME, "w", newline="", encoding="utf-8") as file:

                writer = csv.writer(file)

                writer.writerow([
                    "Expense ID",
                    "Category",
                    "Amount",
                    "Date"
                ])

                for expense in expenses:

                    writer.writerow([
                        expense.get_expense_id(),
                        expense.get_category(),
                        expense.get_amount(),
                        expense.get_date()
                    ])

            print("Expense records saved successfully!")

        except Exception as e:

            print("Error:", e)

    @staticmethod
    def load_expenses():

        expenses = []

        if not os.path.exists(FileHandler.FILE_NAME):
            return expenses

        try:

            with open(FileHandler.FILE_NAME, "r", encoding="utf-8") as file:

                reader = csv.reader(file)

                next(reader, None)

                for row in reader:

                    if len(row) != 4:
                        continue

                    expenses.append(
                        DailyExpense(
                            row[0],
                            row[1],
                            float(row[2]),
                            row[3]
                        )
                    )

        except Exception as e:

            print("Error:", e)

        return expenses