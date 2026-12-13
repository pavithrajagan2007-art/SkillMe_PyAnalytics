
import csv
import json
import os

from tracker import Expense

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "data", "expenses.csv")
JSON_FILE = os.path.join(BASE_DIR, "report.json")


def load_expenses(file_path=CSV_FILE):
    expenses = []
    skipped_rows = 0

    try:
        with open(file_path, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            required = {"date", "category", "description", "amount"}

            if not required.issubset(reader.fieldnames or []):
                raise ValueError("CSV file has an incorrect format.")

            for row in reader:
                try:
                    if not row or any(value is None for value in row.values()):
                        raise ValueError("Incomplete CSV record.")

                    expense = Expense(
                        row["date"],
                        row["category"],
                        row["description"],
                        row["amount"]
                    )

                    expenses.append(expense)

                except (ValueError, TypeError, KeyError, AttributeError):
                    skipped_rows += 1

    except FileNotFoundError:
        print("Expense CSV file was not found.")

    return expenses, skipped_rows


def save_expense(expense, file_path=CSV_FILE):
    os.makedirs(os.path.dirname(file_path) or ".", exist_ok=True)

    file_exists = os.path.exists(file_path) and os.path.getsize(file_path) > 0

    # Ensure a new expense starts on a separate line.
    if file_exists:
        with open(file_path, "rb") as check_file:
            check_file.seek(-1, os.SEEK_END)
            last_character = check_file.read(1)

        if last_character not in (b"\n", b"\r"):
            with open(file_path, "ab") as check_file:
                check_file.write(b"\n")

    with open(file_path, "a", newline="", encoding="utf-8") as file:
        fields = ["date", "category", "description", "amount"]
        writer = csv.DictWriter(file, fieldnames=fields)

        if not file_exists:
            writer.writeheader()

        writer.writerow(expense.to_dict())


def export_report(tracker, file_path=JSON_FILE):
    report = {
        "total_records": len(tracker.get_all_expenses()),
        "total_expenditure": tracker.calculate_total(),
        "category_summary": tracker.category_summary(),
        "expenses": [
            expense.to_dict()
            for expense in tracker.get_all_expenses()
        ]
    }

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    return file_path
