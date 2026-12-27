from utils.file_handler import load_accounts, save_accounts
import math

def show_balance(username):
    accounts = load_accounts()
    balance = accounts[username]["balance"]
    print(f"Your balance: {balance}")

def ask_amount(prompt):
    while True:
        try:
            amount = float(input(prompt))
        except ValueError:
            print("Please enter a number!")
            continue
        if not math.isfinite(amount):
            print("Please enter a number!")
            continue
        if amount <= 0:
            print("Amount must be positive!")
            continue
        return amount

def deposit(username):
    dep_amount = ask_amount("Enter deposit amount: ")
    accounts = load_accounts()
    accounts[username]["balance"] += dep_amount
    accounts[username].setdefault("transactions", []).append({
        "type": "deposit",
        "amount": dep_amount
    })
    save_accounts(accounts)
    print("Deposit added successfully!")
    print(f"New balance: {accounts[username]["balance"]}")

def withdraw(username):
    accounts = load_accounts()
    balance = accounts[username]["balance"]
    if balance <= 0:
        print("No balance yet!")
        return
    while True:
        w_amount = ask_amount("Enter withdraw amount: ")
        if w_amount > balance:
            print("Insufficient funds!")
            continue
        break
    accounts[username]["balance"] -= w_amount
    accounts[username].setdefault("transactions", []).append({
        "type": "withdraw",
        "amount": w_amount
    })
    save_accounts(accounts)
    print("Withdraw done successfully!")
    print(f"Current balance: {accounts[username]["balance"]}")

def show_history(username):
    accounts = load_accounts()
    transactions = accounts[username].get("transactions", [])
    if not transactions:
        print("No transactions yet")
        return
    for transaction in transactions:
        print(f"{transaction['type']}: {transaction['amount']}")




def account_menu(username):
    while True:
        print("1. Show balance.")
        print("2. Deposit.")
        print("3. Withdraw.")
        print("4. Transactions history.")
        print("5. Logout.")

        user_choice = input("Enter your choice: ")
        if user_choice == "1":
            show_balance(username)
        elif user_choice == "2":
            deposit(username)
        elif user_choice == "3":
            withdraw(username)
        elif user_choice == "4":
            show_history(username)
        elif user_choice == "5":
            break
        else:
            print("Invalid choice!")


