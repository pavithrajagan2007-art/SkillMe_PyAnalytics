
import csv
import io
from datetime import datetime

from flask import (
    Flask, render_template, request, redirect,
    url_for, flash, Response
)

import db

app = Flask(__name__)
app.secret_key = "pyanalytics_week4_secret"

db.init_db()


def get_filtered_expenses():
    all_expenses = db.get_all_expenses()

    search = request.args.get("search", "").strip()
    category = request.args.get("category", "").strip()
    month = request.args.get("month", "").strip()

    filtered = all_expenses

    if search:
        filtered = [
            expense for expense in filtered
            if search.lower() in expense[3].lower()
        ]

    if category:
        filtered = [
            expense for expense in filtered
            if expense[2] == category
        ]

    if month:
        filtered = [
            expense for expense in filtered
            if expense[1].startswith(month)
        ]

    return filtered, search, category, month


@app.route("/")
def dashboard():
    expenses = db.get_all_expenses()
    total, categories = db.get_month_summary()
    biggest = max(expenses, key=lambda x: x[4]) if expenses else None

    return render_template(
        "index.html",
        expenses=expenses,
        total=total,
        categories=categories,
        biggest=biggest
    )


@app.route("/expenses")
def expenses_page():
    filtered, search, category, month = get_filtered_expenses()

    all_categories = sorted(set(
        expense[2] for expense in db.get_all_expenses()
    ))

    filtered_total = sum(expense[4] for expense in filtered)

    return render_template(
        "expenses.html",
        expenses=filtered,
        all_categories=all_categories,
        search=search,
        category=category,
        month=month,
        filtered_total=filtered_total
    )


@app.route("/expenses/export")
def export_expenses():
    filtered, search, category, month = get_filtered_expenses()

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow(["Date", "Category", "Description", "Amount"])

    for expense in filtered:
        writer.writerow([
            expense[1], expense[2], expense[3], expense[4]
        ])

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={
            "Content-Disposition":
            "attachment; filename=pyanalytics_expenses.csv"
        }
    )


@app.route("/analytics")
def analytics_page():
    expenses = db.get_all_expenses()
    total, categories = db.get_month_summary()

    # Calculate monthly spending
    monthly_totals = {}

    for expense in expenses:
        month = expense[1][:7]
        monthly_totals[month] = (
            monthly_totals.get(month, 0) + expense[4]
        )

    sorted_months = sorted(monthly_totals)

    month_labels = []
    month_values = []

    for month in sorted_months:
        try:
            label = datetime.strptime(
                month, "%Y-%m"
            ).strftime("%b %Y")
        except ValueError:
            label = month

        month_labels.append(label)
        month_values.append(round(monthly_totals[month], 2))

    # Calculate category information
    category_labels = list(categories.keys())
    category_values = [
        round(value, 2) for value in categories.values()
    ]

    highest_category = (
        max(categories.items(), key=lambda item: item[1])
        if categories else None
    )

    average_expense = (
        total / len(expenses) if expenses else 0
    )

    biggest = max(expenses, key=lambda x: x[4]) if expenses else None

    return render_template(
        "analytics.html",
        total=total,
        expenses=expenses,
        month_labels=month_labels,
        month_values=month_values,
        category_labels=category_labels,
        category_values=category_values,
        highest_category=highest_category,
        average_expense=average_expense,
        biggest=biggest
    )


@app.route("/add", methods=["POST"])
def add():
    date = request.form.get("date", "").strip()
    category = request.form.get("category", "").strip()
    description = request.form.get("description", "").strip()
    amount_text = request.form.get("amount", "").strip()

    try:
        amount = float(amount_text)

        if not date or not category or not description:
            raise ValueError("All fields are required.")

        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        db.add_expense(date, category, description, amount)
        flash("Expense added successfully!", "success")

    except ValueError as error:
        flash(str(error) or "Please enter a valid amount.", "error")

    except Exception:
        flash("Something went wrong. Please try again.", "error")

    return redirect(url_for("dashboard"))


if __name__ == "__main__":
    app.run(debug=True)
