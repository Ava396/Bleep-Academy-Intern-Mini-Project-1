from savings_account import SavingsAccount


class BankManager:

    def __init__(self):
        self.accounts = []

    # Create Account
    def create_account(self, account):
        if self.search_account(account.get_account_number()):
            print("❌ Account already exists.")
            return

        self.accounts.append(account)
        print("✅ Account created successfully!")

    # Search Account
    def search_account(self, account_number):
        for account in self.accounts:
            if account.get_account_number() == account_number:
                return account
        return None

    # Display Accounts
    def display_accounts(self):
        if not self.accounts:
            print("No accounts found.")
            return

        for account in self.accounts:
            account.display_details()

    # Deposit
    def deposit(self, account_number, amount):
        account = self.search_account(account_number)

        if account:
            account.deposit(amount)
            print("✅ Deposit successful.")
        else:
            print("❌ Account not found.")

    # Withdraw
    def withdraw(self, account_number, amount):
        account = self.search_account(account_number)

        if account:
            if account.withdraw(amount):
                print("✅ Withdrawal successful.")
            else:
                print("❌ Insufficient balance.")
        else:
            print("❌ Account not found.")

    # Check Balance
    def check_balance(self, account_number):
        account = self.search_account(account_number)

        if account:
            print(f"Current Balance: ₹{account.get_balance():.2f}")
        else:
            print("❌ Account not found.")

    # Transaction History
    def transaction_history(self, account_number):
        account = self.search_account(account_number)

        if account:
            print("\nTransaction History")

            if not account.get_transactions():
                print("No transactions found.")
            else:
                for transaction in account.get_transactions():
                    print(transaction)

        else:
            print("❌ Account not found.")