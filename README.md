# Bank Account Manager

A command-line banking application written in Python. Users can create an account, log in and manage their balance. Data is stored in a JSON file.

## Features

- Sign up with a unique username and password confirmation
- Login with a limit of 3 attempts
- Passwords stored as salted hashes (PBKDF2-HMAC-SHA256)
- Check balance, deposit and withdraw money
- Transaction history
- Input validation and error handling

## Project structure

- `main.py` - entry point and main menu
- `auth/authentication.py` - sign up and login
- `accounts/account_manager.py` - banking operations
- `utils/file_handler.py` - reading and writing JSON data
- `utils/security.py` - password hashing and verification

## How to run

Requires Python 3.12 or newer. No external libraries are needed.

    python main.py

Run it in a real terminal, because hidden password input may not work in some IDE consoles.

## What I learned

- Organizing code into modules and packages
- Working with JSON files
- Handling errors and validating user input
- Hashing passwords securely
- Refactoring repeated code into functions