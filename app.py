
from flask import Flask, render_template, request, redirect, url_for, flash
import db

app = Flask(__name__)
app.secret_key = "pyanalytics_week4_secret"

# Initialize the existing SQLite database
db.init_db()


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

        if amount < 0:
            raise ValueError("Amount cannot be negative.")

        db.add_expense(date, category, description, amount)
        flash("Expense added successfully!", "success")

    except ValueError as error:
        flash(str(error) or "Please enter a valid amount.", "error")

    except Exception:
        flash("Something went wrong. Please try again.", "error")

    return redirect(url_for("dashboard"))


if __name__ == "__main__":
    app.run(debug=True)
