import csv
import os
from savings_account import SavingsAccount


class FileHandler:

    FILE_NAME = "accounts.csv"

    @staticmethod
    def save_accounts(accounts):
        try:
            with open(FileHandler.FILE_NAME, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)

                # Header
                writer.writerow(["Account Number", "Holder Name", "Balance"])

                for account in accounts:
                    writer.writerow([
                        account.get_account_number(),
                        account.get_holder_name(),
                        account.get_balance()
                    ])

            print("✅ Accounts saved successfully!")

        except Exception as e:
            print("Error saving file:", e)

    @staticmethod
    def load_accounts():
        accounts = []

        if not os.path.exists(FileHandler.FILE_NAME):
            return accounts

        try:
            with open(FileHandler.FILE_NAME, "r", newline="", encoding="utf-8") as file:
                reader = csv.reader(file)

                next(reader, None)

                for row in reader:
                    if len(row) != 3:
                        continue

                    account = SavingsAccount(
                        row[0],
                        row[1],
                        float(row[2])
                    )

                    accounts.append(account)

        except Exception as e:
            print("Error loading file:", e)

        return accounts