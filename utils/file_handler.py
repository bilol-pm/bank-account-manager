import json
from pathlib import Path

FILE_PATH = Path(__file__).parent.parent / "accounts.json"

def load_accounts():
    try:
        with open(FILE_PATH, "r") as file:
            loaded_accounts = json.load(file)
            return loaded_accounts
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_accounts(accounts):
    with open(FILE_PATH, "w") as file:
        json.dump(accounts, file, indent=4)