
import argparse
import json
import os
import sqlite3
from datetime import datetime

import db
from tracker import Expense
from storage import load_expenses


def display_expenses(expenses):
    print("\n" + "=" * 75)
    print(f"{'DATE':<15}{'CATEGORY':<18}{'DESCRIPTION':<25}{'AMOUNT':>12}")
    print("-" * 75)

    for expense in expenses:
        print(
            f"{expense[1]:<15}"
            f"{expense[2]:<18}"
            f"{expense[3]:<25}"
            f"Rs. {expense[4]:>9.2f}"
        )

    print("=" * 75)


def import_command(file_path):
    if not os.path.isfile(file_path):
        print(f"Error: CSV file not found: {file_path}")
        return

    try:
        expenses, skipped = load_expenses(file_path)
        imported, duplicates = db.import_expenses(expenses)

        print("\nCSV import completed successfully!")
        print("New records imported:", imported)
        print("Duplicates skipped:", duplicates)
        print("Invalid rows skipped:", skipped)

    except (OSError, ValueError, sqlite3.Error) as error:
        print("Import failed:", error)


def add_command():
    print("\nADD NEW EXPENSE")

    try:
        date = input("Enter date (YYYY-MM-DD): ").strip()
        category = input("Enter category: ").strip()
        description = input("Enter description: ").strip()
        amount = input("Enter amount: ").strip()

        expense = Expense(date, category, description, amount)

        db.add_expense(
            expense.date,
            expense.category,
            expense.description,
            expense.amount
        )

        print("\nExpense added successfully!")

    except (ValueError, OSError, sqlite3.Error) as error:
        print("\nCould not add expense:", error)


def summary_command(month=None):
    try:
        if month:
            datetime.strptime(month, "%Y-%m")

        total, categories = db.get_month_summary(month)

        heading = (
            f"EXPENSE SUMMARY - {month}"
            if month else "OVERALL EXPENSE SUMMARY"
        )

        print("\n" + "=" * 45)
        print(heading)
        print("=" * 45)

        print(f"\nTotal Expenditure: Rs. {total:.2f}")
        print("\nCATEGORY-WISE SUMMARY")

        if categories:
            for category, amount in sorted(categories.items()):
                print(f"{category:<20} Rs. {amount:.2f}")
        else:
            print("No expenses found.")

        print("=" * 45)

    except ValueError:
        print("Error: Month must be in YYYY-MM format (example: 2026-12).")

    except (OSError, sqlite3.Error) as error:
        print("Could not generate summary:", error)


def show_command():
    try:
        expenses = db.get_all_expenses()

        if expenses:
            print(f"\nTotal records: {len(expenses)}")
            display_expenses(expenses)
        else:
            print("\nNo expenses available.")

    except sqlite3.Error as error:
        print("Could not retrieve expenses:", error)


def biggest_command():
    try:
        expenses = db.get_all_expenses()

        if not expenses:
            print("\nNo expenses available.")
            return

        biggest = max(expenses, key=lambda expense: expense[4])

        print("\nBIGGEST EXPENSE")
        print("Date:", biggest[1])
        print("Category:", biggest[2])
        print("Description:", biggest[3])
        print(f"Amount: Rs. {biggest[4]:.2f}")

    except sqlite3.Error as error:
        print("Could not find biggest expense:", error)


def search_command(keyword):
    try:
        expenses = db.get_all_expenses()
        keyword = keyword.strip().lower()

        results = [
            expense for expense in expenses
            if keyword in expense[2].lower()
            or keyword in expense[3].lower()
        ]

        if results:
            print(f"\nFound {len(results)} matching record(s).")
            display_expenses(results)
        else:
            print("\nNo matching expenses found.")

    except sqlite3.Error as error:
        print("Search failed:", error)


def export_command():
    try:
        expenses = db.get_all_expenses()

        report = {
            "total_records": len(expenses),
            "total_expenditure": sum(item[4] for item in expenses),
            "category_summary": {},
            "expenses": []
        }

        for item in expenses:
            expense_id, date, category, description, amount = item

            report["category_summary"][category] = (
                report["category_summary"].get(category, 0) + amount
            )

            report["expenses"].append({
                "id": expense_id,
                "date": date,
                "category": category,
                "description": description,
                "amount": amount
            })

        output_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "report.json"
        )

        with open(output_path, "w", encoding="utf-8") as file:
            json.dump(report, file, indent=4)

        print("\nReport exported successfully!")
        print("Saved as:", output_path)

    except (OSError, sqlite3.Error) as error:
        print("Could not export report:", error)


def menu():
    while True:
        print("\n")
        print("=" * 50)
        print("       PyAnalytics - Expense Tracker")
        print("=" * 50)
        print("1. Show All Expenses")
        print("2. Show Total and Category Summary")
        print("3. Show Biggest Expense")
        print("4. Add New Expense")
        print("5. Search Expenses")
        print("6. Export Report to JSON")
        print("7. Import CSV into SQLite")
        print("8. Monthly Expense Summary")
        print("9. Exit")
        print("=" * 50)

        choice = input("Enter your choice (1-9): ").strip()

        if choice == "1":
            show_command()

        elif choice == "2":
            summary_command()

        elif choice == "3":
            biggest_command()

        elif choice == "4":
            add_command()

        elif choice == "5":
            keyword = input("Enter category or description to search: ")
            search_command(keyword)

        elif choice == "6":
            export_command()

        elif choice == "7":
            file_path = input(
                "Enter CSV file path (press Enter for data/expenses.csv): "
            ).strip()

            if not file_path:
                file_path = os.path.join(
                    os.path.dirname(os.path.abspath(__file__)),
                    "data",
                    "expenses.csv"
                )

            import_command(file_path)

        elif choice == "8":
            month = input("Enter month (YYYY-MM): ").strip()
            summary_command(month)

        elif choice == "9":
            print("\nThank you for using PyAnalytics!")
            print("Goodbye!")
            break

        else:
            print("\nInvalid choice! Please enter a number between 1 and 9.")


def main():
    parser = argparse.ArgumentParser(
        description="PyAnalytics - Local Automation & Data Processing Hub"
    )

    subparsers = parser.add_subparsers(dest="command")

    import_parser = subparsers.add_parser(
        "import",
        help="Import expenses from a CSV file"
    )
    import_parser.add_argument("file", help="CSV file path")

    subparsers.add_parser("add", help="Add a new expense")
    subparsers.add_parser("show", help="Show all expenses")
    subparsers.add_parser("biggest", help="Show the biggest expense")
    subparsers.add_parser("export", help="Export expenses to JSON")

    summary_parser = subparsers.add_parser(
        "summary",
        help="Show expense summary"
    )
    summary_parser.add_argument(
        "--month",
        help="Filter by month (YYYY-MM)"
    )

    search_parser = subparsers.add_parser(
        "search",
        help="Search expenses by category or description"
    )
    search_parser.add_argument("keyword", help="Search keyword")

    args = parser.parse_args()

    try:
        db.init_db()

        if args.command is None:
            menu()

        elif args.command == "import":
            import_command(args.file)

        elif args.command == "add":
            add_command()

        elif args.command == "show":
            show_command()

        elif args.command == "biggest":
            biggest_command()

        elif args.command == "summary":
            summary_command(args.month)

        elif args.command == "search":
            search_command(args.keyword)

        elif args.command == "export":
            export_command()

    except (OSError, sqlite3.Error) as error:
        print("Database error:", error)


if __name__ == "__main__":
    main()
