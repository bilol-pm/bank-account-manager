from auth.authentication import sign_up, login
from accounts.account_manager import account_menu

def main():
    while True:
        print("======= Welcome to Bank Account Manager.=======")
        print("1. Sign Up.")
        print("2. Login.")
        print("3. Exit.")
        user_choice = input("Enter your choice: ")
        if user_choice == "1":
            sign_up()
        elif user_choice == "2":
            username = login()
            if username is not None:
                print(f"Welcome {username}")
                account_menu(username)
        elif user_choice == "3":
            print("Good bye!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()