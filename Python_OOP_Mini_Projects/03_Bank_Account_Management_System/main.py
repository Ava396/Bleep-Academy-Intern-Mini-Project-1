from savings_account import SavingsAccount
from bank_manager import BankManager
from file_handler import FileHandler


def main():
    manager = BankManager()

    # Load saved accounts
    manager.accounts = FileHandler.load_accounts()

    while True:
        print("\n========== Bank Account Management ==========")
        print("1. Create Account")
        print("2. Display Accounts")
        print("3. Deposit Money")
        print("4. Withdraw Money")
        print("5. Check Balance")
        print("6. Transaction History")
        print("7. Save Accounts")
        print("8. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 1:
                acc_no = input("Account Number: ")
                name = input("Account Holder Name: ")
                balance = float(input("Initial Balance: "))

                account = SavingsAccount(acc_no, name, balance)
                manager.create_account(account)

            elif choice == 2:
                manager.display_accounts()

            elif choice == 3:
                acc_no = input("Account Number: ")
                amount = float(input("Deposit Amount: "))
                manager.deposit(acc_no, amount)

            elif choice == 4:
                acc_no = input("Account Number: ")
                amount = float(input("Withdraw Amount: "))
                manager.withdraw(acc_no, amount)

            elif choice == 5:
                acc_no = input("Account Number: ")
                manager.check_balance(acc_no)

            elif choice == 6:
                acc_no = input("Account Number: ")
                manager.transaction_history(acc_no)

            elif choice == 7:
                FileHandler.save_accounts(manager.accounts)

            elif choice == 8:
                FileHandler.save_accounts(manager.accounts)
                print("👋 Thank you for using Bank Account Management System!")
                break

            else:
                print("❌ Invalid choice. Please enter 1-8.")

        except ValueError:
            print("❌ Please enter valid numeric input.")

        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    main()