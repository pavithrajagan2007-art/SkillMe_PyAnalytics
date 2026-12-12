
import csv
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "data", "expenses.csv")


def load_expenses():
    expenses = []

    try:
        with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            required_columns = {"date", "category", "description", "amount"}

            if not required_columns.issubset(reader.fieldnames or []):
                print("Error: CSV file has an incorrect format.")
                return []

            for row_number, row in enumerate(reader, start=2):
                try:
                    amount = float(row["amount"])

                    if amount < 0:
                        raise ValueError

                    row["amount"] = amount
                    expenses.append(row)

                except (ValueError, TypeError):
                    print(f"Skipping invalid data in row {row_number}.")

    except FileNotFoundError:
        print("Error: expenses.csv file was not found.")

    except OSError as error:
        print("Unable to read CSV file:", error)

    return expenses


def display_expenses(expenses):
    print("\n" + "=" * 75)
    print("                         ALL EXPENSES")
    print("=" * 75)
    print(f"{'DATE':<15}{'CATEGORY':<18}{'DESCRIPTION':<25}{'AMOUNT':>12}")
    print("-" * 75)

    for expense in expenses:
        print(
            f"{expense['date']:<15}"
            f"{expense['category']:<18}"
            f"{expense['description']:<25}"
            f"Rs. {expense['amount']:>7.2f}"
        )

    print("=" * 75)


def calculate_total(expenses):
    return sum(expense["amount"] for expense in expenses)


def category_summary(expenses):
    totals = {}

    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0) + expense["amount"]

    return totals


def biggest_expense(expenses):
    return max(expenses, key=lambda expense: expense["amount"])


def show_total(expenses):
    print(f"\nTotal Expenditure: Rs. {calculate_total(expenses):.2f}")


def show_category_summary(expenses):
    print("\nCATEGORY-WISE EXPENDITURE")
    print("-" * 40)

    for category, amount in category_summary(expenses).items():
        print(f"{category:<20} Rs. {amount:.2f}")


def show_biggest_expense(expenses):
    biggest = biggest_expense(expenses)

    print("\nBIGGEST EXPENSE")
    print("-" * 40)
    print("Description:", biggest["description"])
    print("Category:", biggest["category"])
    print(f"Amount: Rs. {biggest['amount']:.2f}")


def main():
    expenses = load_expenses()

    if not expenses:
        print("\nNo valid expense records found.")
        return

    while True:
        print("\n" + "=" * 45)
        print("       PyAnalytics - Expense Tracker")
        print("=" * 45)
        print("1. Show All Expenses")
        print("2. Show Total Expenditure")
        print("3. Category-wise Summary")
        print("4. Biggest Expense")
        print("5. Exit")
        print("=" * 45)

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            display_expenses(expenses)
        elif choice == "2":
            show_total(expenses)
        elif choice == "3":
            show_category_summary(expenses)
        elif choice == "4":
            show_biggest_expense(expenses)
        elif choice == "5":
            print("\nThank you for using PyAnalytics!")
            break
        else:
            print("\nInvalid choice! Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
