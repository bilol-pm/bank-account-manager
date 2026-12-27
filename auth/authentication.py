from getpass import getpass
from utils.file_handler import load_accounts, save_accounts
from utils.security import hash_password, verify_password


def sign_up():
    accounts = load_accounts()
    while True:
        username = input("Enter your username: ").strip()

        if not username:
            print("Username cannot be empty!")
            continue

        if username in accounts:
            print("This username is used!")
            continue
        break

    while True:
        user_password = getpass("Enter your password: ")

        if len(user_password) < 8:
            print("Password should be at least 8 characters!")
            continue

        confirm_password = getpass("Confirm your password: ")

        if confirm_password != user_password:
            print("Passwords do not match! Please try again!")
            continue
        break

    salt, password_hash = hash_password(user_password)

    accounts[username] = {
        "salt": salt,
        "password_hash": password_hash,
        "balance": 0
    }
    save_accounts(accounts)
    print("Registration successful!")

def login():
    accounts = load_accounts()
    for attempts in range(3):
        username = input("Enter username: ").strip()
        password = getpass("Enter password: ")
        if username not in accounts or not verify_password(password, accounts[username]["salt"], accounts[username]["password_hash"]):
            print("Invalid username or password!")
            continue
        print("Login successful!")
        return username
    return None


