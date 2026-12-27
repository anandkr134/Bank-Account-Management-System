
import json
import os
from datetime import datetime


FILE_NAME = "accounts.json"


class BankAccount:

    def __init__(self, account_number, name, pin, balance=0):
        self.account_number = account_number
        self.name = name
        self.pin = pin
        self.balance = balance
        self.transactions = []

    
    def deposit(self, amount):

        if amount <= 0:
            print("Amount must be greater than zero!")
            return False

        self.balance = round(self.balance + amount, 2)

        self.transactions.append({
            "type": "Deposit",
            "amount": amount,
            "date": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        })

        print("Money deposited successfully!")
        return True

    
    def withdraw(self, amount):

        if amount <= 0:
            print("Amount must be greater than zero!")
            return False

        if amount > self.balance:
            print("Insufficient balance!")
            return False

        self.balance = round(self.balance - amount, 2)

        self.transactions.append({
            "type": "Withdrawal",
            "amount": amount,
            "date": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        })

        print("Money withdrawn successfully!")
        return True

    
    def check_balance(self):

        print("\n========== ACCOUNT BALANCE ==========")
        print("Account Holder:", self.name)
        print("Account Number:", self.account_number)
        print("Available Balance: Rs.", f"{self.balance:.2f}")

    
    def transaction_history(self):

        print("\n========== TRANSACTION HISTORY ==========")

        if not self.transactions:
            print("No transactions available.")
            return

        for index, transaction in enumerate(
            self.transactions, start=1
        ):

            print(f"\nTransaction {index}")
            print("Type:", transaction["type"])
            print("Amount: Rs.", transaction["amount"])
            print("Date:", transaction["date"])



class BankSystem:

    def __init__(self):
        self.accounts = self.load_accounts()

    
    def load_accounts(self):

        if os.path.exists(FILE_NAME):

            try:
                with open(FILE_NAME, "r", encoding="utf-8") as file:
                    return json.load(file)

            except (json.JSONDecodeError, OSError):
                print("Warning: Unable to load account data.")
                return []

        return []

    
    def save_accounts(self):

        with open(FILE_NAME, "w", encoding="utf-8") as file:
            json.dump(self.accounts, file, indent=4)

    
    def find_account(self, account_number):

        for account in self.accounts:

            if account["account_number"] == account_number:
                return account

        return None

    
    def generate_account_number(self):

        numbers = [
            int(account["account_number"])
            for account in self.accounts
        ]

        if not numbers:
            return "100001"

        return str(max(numbers) + 1)

    
    def create_account(self):

        print("\n========== CREATE BANK ACCOUNT ==========")

        name = input("Enter account holder name: ").strip()

        if not name:
            print("Name cannot be empty!")
            return

        pin = input("Create a 4-digit PIN: ").strip()

        if len(pin) != 4 or not pin.isdigit():
            print("PIN must contain exactly 4 digits!")
            return

        account_number = self.generate_account_number()

        account = {
            "account_number": account_number,
            "name": name,
            "pin": pin,
            "balance": 0.0,
            "transactions": []
        }

        self.accounts.append(account)
        self.save_accounts()

        print("\nAccount created successfully!")
        print("Account Holder:", name)
        print("Account Number:", account_number)
        print("Opening Balance: Rs. 0.00")

    
    def authenticate_account(self):

        account_number = input("Enter account number: ").strip()

        account = self.find_account(account_number)

        if account is None:
            print("Account not found!")
            return None

        pin = input("Enter your 4-digit PIN: ").strip()

        if pin != account["pin"]:
            print("Incorrect PIN!")
            return None

        return account

    
    def deposit_money(self):

        print("\n========== DEPOSIT MONEY ==========")

        account = self.authenticate_account()

        if account is None:
            return

        try:
            amount = float(input("Enter deposit amount: Rs. "))

            bank_account = self.convert_account(account)

            if bank_account.deposit(amount):
                self.update_account(account, bank_account)

        except ValueError:
            print("Please enter a valid amount!")

    
    def withdraw_money(self):

        print("\n========== WITHDRAW MONEY ==========")

        account = self.authenticate_account()

        if account is None:
            return

        try:
            amount = float(input("Enter withdrawal amount: Rs. "))

            bank_account = self.convert_account(account)

            if bank_account.withdraw(amount):
                self.update_account(account, bank_account)

        except ValueError:
            print("Please enter a valid amount!")

    
    def convert_account(self, account):

        bank_account = BankAccount(
            account["account_number"],
            account["name"],
            account["pin"],
            account["balance"]
        )

        bank_account.transactions = account["transactions"]

        return bank_account

    
    def update_account(self, old_account, new_account):

        old_account["balance"] = new_account.balance
        old_account["transactions"] = new_account.transactions

        self.save_accounts()

    
    def check_balance(self):

        print("\n========== CHECK BALANCE ==========")

        account = self.authenticate_account()

        if account is None:
            return

        bank_account = self.convert_account(account)
        bank_account.check_balance()

    
    def view_transactions(self):

        print("\n========== TRANSACTION HISTORY ==========")

        account = self.authenticate_account()

        if account is None:
            return

        bank_account = self.convert_account(account)
        bank_account.transaction_history()

    
    def run(self):

        while True:

            print("\n========== BANK MANAGEMENT SYSTEM ==========")

            print("1. Create Account")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Check Balance")
            print("5. Transaction History")
            print("6. Exit")

            choice = input("\nEnter your choice (1-6): ").strip()

            if choice == "1":
                self.create_account()

            elif choice == "2":
                self.deposit_money()

            elif choice == "3":
                self.withdraw_money()

            elif choice == "4":
                self.check_balance()

            elif choice == "5":
                self.view_transactions()

            elif choice == "6":
                print("\nThank you for using Bank Management System!")
                break

            else:
                print("Invalid choice! Please select between 1 and 6.")



if __name__ == "__main__":

    bank = BankSystem()
    bank.run()
