
from datetime import datetime
import math


class Expense:
    def __init__(self, date, category, description, amount):
        self.date = str(date or "").strip()
        self.category = str(category or "").strip().title()
        self.description = " ".join(str(description or "").split())

        if not self.date:
            raise ValueError("Date cannot be empty.")

        if not self.category:
            raise ValueError("Category cannot be empty.")

        if not self.description:
            raise ValueError("Description cannot be empty.")

        # Check whether the date follows YYYY-MM-DD format.
        try:
            datetime.strptime(self.date, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Date must be in YYYY-MM-DD format.")

        try:
            self.amount = float(amount)
        except (ValueError, TypeError):
            raise ValueError("Amount must be a valid number.")

        if not math.isfinite(self.amount) or self.amount < 0:
            raise ValueError("Amount must be a non-negative valid number.")

    def to_dict(self):
        return {
            "date": self.date,
            "category": self.category,
            "description": self.description,
            "amount": self.amount
        }


class ExpenseTracker:
    def __init__(self):
        self.expenses = []

    def add_expense(self, expense):
        self.expenses.append(expense)

    def get_all_expenses(self):
        return self.expenses

    def search_expenses(self, keyword):
        keyword = keyword.strip().lower()

        return [
            expense for expense in self.expenses
            if keyword in expense.category.lower()
            or keyword in expense.description.lower()
        ]

    def calculate_total(self):
        return sum(expense.amount for expense in self.expenses)

    def category_summary(self):
        totals = {}

        for expense in self.expenses:
            category = expense.category
            totals[category] = totals.get(category, 0) + expense.amount

        return totals

    def biggest_expense(self):
        if not self.expenses:
            return None

        return max(self.expenses, key=lambda expense: expense.amount)
