from expense_actions import add_expense, delete_expense
from reports import category_summary, view_expenses
from storage import load_expenses


def main():
    expenses = load_expenses()
    print("Welcome to Student Expense Tracker!")

    while True:
        print("\nMenu:")
        print("  1. Add Expense")
        print("  2. View All Expenses")
        print("  3. Summary by Category")
        print("  4. Delete an Expense")
        print("  5. Exit")

        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            category_summary(expenses)
        elif choice == "4":
            delete_expense(expenses)
        elif choice == "5":
            print("Goodbye! Your expenses are saved in expenses.json.")
            break
        else:
            print("Invalid option. Please choose between 1 and 5.")


if __name__ == "__main__":
    main()