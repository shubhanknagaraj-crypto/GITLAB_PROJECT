from datetime import datetime

from reports import view_expenses
from storage import CATEGORIES, save_expenses


def add_expense(expenses):
    print("\n--- Add Expense ---")
    for idx, cat in enumerate(CATEGORIES, start=1):
        print(f"  {idx}. {cat}")

    choice = input("Choose category number (or type custom name): ").strip()
    if choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES):
        category = CATEGORIES[int(choice) - 1]
    elif choice:
        category = choice.title()
    else:
        print("Category cannot be empty.")
        return

    amount_str = input("Enter amount (₹): ").strip()
    try:
        amount = float(amount_str)
        if amount <= 0:
            raise ValueError
    except ValueError:
        print("Please enter a valid positive number.")
        return

    note = input("Short description (optional): ").strip()
    date_str = datetime.now().strftime("%Y-%m-%d")

    expense = {
        "id": (expenses[-1]["id"] + 1) if expenses else 1,
        "date": date_str,
        "category": category,
        "amount": round(amount, 2),
        "note": note or "-",
    }
    expenses.append(expense)
    save_expenses(expenses)
    print(f"Saved: ₹{expense['amount']:.2f} under {category}.")


def delete_expense(expenses):
    view_expenses(expenses)
    if not expenses:
        return

    target = input("\nEnter the ID of the expense to delete (or press Enter to cancel): ").strip()
    if not target:
        return
    if not target.isdigit():
        print("Invalid ID.")
        return

    target_id = int(target)
    for idx, exp in enumerate(expenses):
        if exp["id"] == target_id:
            removed = expenses.pop(idx)
            save_expenses(expenses)
            print(f"Deleted ID {removed['id']} ({removed['category']} - ₹{removed['amount']:.2f}).")
            return

    print(f"No expense found with ID {target_id}.")