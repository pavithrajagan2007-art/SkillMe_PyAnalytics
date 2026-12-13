
from datetime import datetime
import math

from tracker import Expense, ExpenseTracker
from storage import load_expenses, save_expense, export_report


def display_expenses(expenses):
    print("\n" + "=" * 75)
    print(f"{'DATE':<15}{'CATEGORY':<18}{'DESCRIPTION':<25}{'AMOUNT':>12}")
    print("-" * 75)

    for expense in expenses:
        print(
            f"{expense.date:<15}"
            f"{expense.category:<18}"
            f"{expense.description:<25}"
            f"Rs. {expense.amount:>7.2f}"
        )

    print("=" * 75)


def show_summary(tracker):
    print(f"\nTotal Expenditure: Rs. {tracker.calculate_total():.2f}")

    print("\nCATEGORY-WISE SUMMARY")
    for category, amount in tracker.category_summary().items():
        print(f"{category:<20} Rs. {amount:.2f}")

    biggest = tracker.biggest_expense()

    if biggest:
        print("\nBIGGEST EXPENSE")
        print(biggest.description, "-", f"Rs. {biggest.amount:.2f}")


def add_new_expense(tracker):
    print("\nADD NEW EXPENSE")

    try:
        date = input("Enter date (YYYY-MM-DD): ").strip()
        datetime.strptime(date, "%Y-%m-%d")

        category = input("Enter category: ").strip()
        description = input("Enter description: ").strip()
        amount = float(input("Enter amount: "))

        if not math.isfinite(amount) or amount < 0:
            raise ValueError("Enter a valid non-negative amount.")

        expense = Expense(date, category, description, amount)

        save_expense(expense)
        tracker.add_expense(expense)

        print("\nExpense added successfully!")

    except ValueError as error:
        print("\nInvalid input:", error)

    except OSError as error:
        print("\nCould not save expense:", error)


def search_expenses(tracker):
    keyword = input("\nEnter category or description to search: ")

    results = tracker.search_expenses(keyword)

    if results:
        print(f"\nFound {len(results)} matching record(s).")
        display_expenses(results)
    else:
        print("\nNo matching expenses found.")


def main():
    tracker = ExpenseTracker()

    try:
        expenses, skipped = load_expenses()

        for expense in expenses:
            tracker.add_expense(expense)

    except (OSError, ValueError) as error:
        print("Could not load expense data:", error)
        return

    print("\nWelcome to PyAnalytics!")
    print("Records loaded:", len(expenses))
    print("Invalid records skipped:", skipped)

    while True:
        print("\n" + "=" * 45)
        print("       PyAnalytics - Expense Tracker")
        print("=" * 45)
        print("1. Show All Expenses")
        print("2. Show Total and Category Summary")
        print("3. Show Biggest Expense")
        print("4. Add New Expense")
        print("5. Search Expenses")
        print("6. Export Report to JSON")
        print("7. Exit")
        print("=" * 45)

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            display_expenses(tracker.get_all_expenses())

        elif choice == "2":
            print(f"\nTotal Expenditure: Rs. {tracker.calculate_total():.2f}")
            print("\nCATEGORY-WISE SUMMARY")

            for category, amount in tracker.category_summary().items():
                print(f"{category:<20} Rs. {amount:.2f}")

        elif choice == "3":
            biggest = tracker.biggest_expense()

            if biggest:
                print("\nBIGGEST EXPENSE")
                print("Description:", biggest.description)
                print("Category:", biggest.category)
                print(f"Amount: Rs. {biggest.amount:.2f}")
            else:
                print("\nNo expenses available.")

        elif choice == "4":
            add_new_expense(tracker)

        elif choice == "5":
            search_expenses(tracker)

        elif choice == "6":
            try:
                path = export_report(tracker)
                print("\nReport exported successfully!")
                print("Saved as:", path)
            except OSError as error:
                print("\nCould not export report:", error)

        elif choice == "7":
            print("\nThank you for using PyAnalytics!")
            break

        else:
            print("\nInvalid choice! Enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
