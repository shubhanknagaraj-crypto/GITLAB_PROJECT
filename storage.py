"""Part 1: Configuration and JSON file storage."""

import json
import os

DATA_FILE = "expenses.json"
CATEGORIES = ["Food", "Travel", "Books & Study", "Hostel/Rent", "Entertainment", "Other"]


def load_expenses():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
    return []


def save_expenses(expenses):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=2)