import json
import os


class BankAccount:
    def __init__(self, account_number, name, balance=0):
        self.account_number = account_number
        self.name = name
        self.balance = balance

    
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Rs. {amount} deposited successfully.")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount.")
        elif amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= amount
            print(f"Rs. {amount} withdrawn successfully.")

    def check_balance(self):
        print(f"Current Balance: Rs. {self.balance}")

    def display_info(self):
        print("\n===== ACCOUNT DETAILS =====")
        print(f"Account Number : {self.account_number}")
        print(f"Account Holder : {self.name}")
        print(f"Balance        : Rs. {self.balance}")

class Bank:
    def __init__(self):
        self.accounts = {}
        self.filename = "accounts.json"
        self.load_data()

    def create_account(self):
        account_number = input("Enter Account Number: ")

        if account_number in self.accounts:
            print("Account already exists.")
            return

        name = input("Enter Account Holder Name: ")
        balance = float(input("Enter Initial Balance: "))

        self.accounts[account_number] = BankAccount(
            account_number, name, balance
        )

        print("Account created successfully.")
        self.save_data()

    def find_account(self, account_number):
        return self.accounts.get(account_number)

    def deposit_money(self):
        account_number = input("Enter Account Number: ")
        account = self.find_account(account_number)

        if account:
            amount = float(input("Enter Deposit Amount: "))
            account.deposit(amount)
            self.save_data()
        else:
            print("Account not found.")

    def withdraw_money(self):
        account_number = input("Enter Account Number: ")
        account = self.find_account(account_number)

        if account:
            amount = float(input("Enter Withdrawal Amount: "))
            account.withdraw(amount)
            self.save_data()
        else:
            print("Account not found.")

    def check_balance(self):
        account_number = input("Enter Account Number: ")
        account = self.find_account(account_number)

        if account:
            account.check_balance()
        else:
            print("Account not found.")

    def view_account(self):
        account_number = input("Enter Account Number: ")
        account = self.find_account(account_number)

        if account:
            account.display_info()
        else:
            print("Account not found.")

    def save_data(self):
        data = {}

        for acc_no, account in self.accounts.items():
            data[acc_no] = {
                "name": account.name,
                "balance": account.balance
            }

        with open(self.filename, "w") as file:
            json.dump(data, file, indent=4)

    def load_data(self):
        if not os.path.exists(self.filename):
            return

        with open(self.filename, "r") as file:
            data = json.load(file)

        for acc_no, info in data.items():
            self.accounts[acc_no] = BankAccount(
                acc_no,
                info["name"],
                info["balance"]
            )


def main():
    bank = Bank()

    while True:
        print("\n===== BANK MANAGEMENT SYSTEM =====")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. View Account Details")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            bank.create_account()

        elif choice == "2":
            bank.deposit_money()

        elif choice == "3":
            bank.withdraw_money()

        elif choice == "4":
            bank.check_balance()

        elif choice == "5":
            bank.view_account()

        elif choice == "6":
            print("Thank you for using Bank Management System.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()