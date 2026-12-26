
import pytest

import db
import app as flask_app


@pytest.fixture
def client(tmp_path, monkeypatch):
    # Create a separate temporary database for every test
    test_db = tmp_path / "test_expenses.db"
    monkeypatch.setattr(db, "DB_FILE", str(test_db))

    db.init_db()

    flask_app.app.config["TESTING"] = True

    with flask_app.app.test_client() as test_client:
        yield test_client


def test_dashboard_loads(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"PyAnalytics" in response.data


def test_add_expense(client):
    response = client.post(
        "/add",
        data={
            "date": "2026-12-23",
            "category": "Food",
            "description": "Test Meal",
            "amount": "100"
        },
        follow_redirects=True
    )

    assert response.status_code == 200
    assert len(db.get_all_expenses()) == 1
    assert b"Test Meal" in response.data


def test_missing_fields(client):
    response = client.post(
        "/add",
        data={
            "date": "2026-12-23",
            "category": "",
            "description": "Test",
            "amount": "100"
        },
        follow_redirects=True
    )

    assert b"All fields are required." in response.data
    assert len(db.get_all_expenses()) == 0


def test_negative_amount(client):
    response = client.post(
        "/add",
        data={
            "date": "2026-12-23",
            "category": "Food",
            "description": "Negative Test",
            "amount": "-50"
        },
        follow_redirects=True
    )

    assert b"Amount must be greater than zero." in response.data
    assert len(db.get_all_expenses()) == 0


def test_analytics_page_loads(client):
    db.add_expense(
        "2026-12-23", "Food", "Lunch", 150
    )

    response = client.get("/analytics")

    assert response.status_code == 200
    assert b"Analytics & Reports" in response.data
    assert b"Monthly Spending Trend" in response.data
    assert b"Category Distribution" in response.data


def test_month_filter(client):
    db.add_expense(
        "2026-12-10", "Food", "December Lunch", 150
    )
    db.add_expense(
        "2026-11-10", "Shopping", "November Shoes", 500
    )

    response = client.get("/expenses?month=2026-12")

    assert response.status_code == 200
    assert b"December Lunch" in response.data
    assert b"November Shoes" not in response.data
