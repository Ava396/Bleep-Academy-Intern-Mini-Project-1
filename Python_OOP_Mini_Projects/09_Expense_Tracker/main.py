from daily_expense import DailyExpense
from expense_manager import ExpenseManager
from file_handler import FileHandler


def main():

    manager = ExpenseManager()

    manager.expenses = FileHandler.load_expenses()

    while True:

        print("\n===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. Display Expenses")
        print("3. Search Expense")
        print("4. Calculate Total Expense")
        print("5. Delete Expense")
        print("6. Save Records")
        print("7. Exit")

        try:

            choice = int(input("Enter Choice: "))

            if choice == 1:

                expense = DailyExpense(
                    input("Expense ID: "),
                    input("Category: "),
                    float(input("Amount: ")),
                    input("Date (DD-MM-YYYY): ")
                )

                manager.add_expense(expense)

            elif choice == 2:

                manager.display_expenses()

            elif choice == 3:

                expense = manager.search_expense(
                    input("Expense ID: ")
                )

                if expense:
                    expense.display_details()
                else:
                    print("Expense not found.")

            elif choice == 4:

                manager.calculate_total()

            elif choice == 5:

                manager.delete_expense(
                    input("Expense ID: ")
                )

            elif choice == 6:

                FileHandler.save_expenses(
                    manager.expenses
                )

            elif choice == 7:

                FileHandler.save_expenses(
                    manager.expenses
                )

                print("Thank you!")
                break

            else:

                print("Invalid choice.")

        except ValueError:

            print("Invalid input.")

        except Exception as e:

            print("Error:", e)


if __name__ == "__main__":
    main()