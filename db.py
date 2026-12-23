from contextlib import contextmanager
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(BASE_DIR, "data", "expenses.db")



@contextmanager
def get_connection():
    os.makedirs(os.path.dirname(DB_FILE), exist_ok=True)
    connection = sqlite3.connect(DB_FILE)

    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()



def init_db():
    """Create the expenses table if it does not exist."""
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                category TEXT NOT NULL,
                description TEXT NOT NULL,
                amount REAL NOT NULL CHECK(amount >= 0)
            )
        """)


def add_expense(date, category, description, amount):
    """Insert one expense using parameterized SQL."""
    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO expenses (date, category, description, amount)
            VALUES (?, ?, ?, ?)
            """,
            (date, category, description, amount)
        )
        return cursor.lastrowid


def import_expenses(expenses):
    """Import expenses while avoiding exact duplicate records."""
    imported = 0
    skipped = 0

    with get_connection() as connection:
        for expense in expenses:
            values = (
                expense.date,
                expense.category,
                expense.description,
                expense.amount
            )

            existing = connection.execute(
                """
                SELECT id FROM expenses
                WHERE date = ? AND category = ?
                AND description = ? AND amount = ?
                """,
                values
            ).fetchone()

            if existing:
                skipped += 1
            else:
                connection.execute(
                    """
                    INSERT INTO expenses
                    (date, category, description, amount)
                    VALUES (?, ?, ?, ?)
                    """,
                    values
                )
                imported += 1

    return imported, skipped


def get_all_expenses():
    """Retrieve all expenses from the database."""
    with get_connection() as connection:
        cursor = connection.execute(
            """
            SELECT id, date, category, description, amount
            FROM expenses
            ORDER BY date DESC, id DESC
            """
        )
        return cursor.fetchall()


def get_month_summary(month=None):
    """Calculate total expenditure and category totals."""
    with get_connection() as connection:
        if month:
            rows = connection.execute(
                """
                SELECT category, SUM(amount)
                FROM expenses
                WHERE substr(date, 1, 7) = ?
                GROUP BY category
                """,
                (month,)
            ).fetchall()
        else:
            rows = connection.execute(
                """
                SELECT category, SUM(amount)
                FROM expenses
                GROUP BY category
                """
            ).fetchall()

    category_totals = {
        category: total for category, total in rows
    }
    grand_total = sum(category_totals.values())

    return grand_total, category_totals
