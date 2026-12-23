
import unittest
import tempfile
import os

import db
import app as flask_app


class TestPyAnalytics(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()

        # Use a separate temporary database for every test
        db.DB_FILE = os.path.join(self.temp_dir.name, "test_expenses.db")
        db.init_db()

        flask_app.app.config["TESTING"] = True
        self.client = flask_app.app.test_client()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_dashboard_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"PyAnalytics", response.data)

    def test_add_expense(self):
        response = self.client.post(
            "/add",
            data={
                "date": "2026-12-23",
                "category": "Food",
                "description": "Test Meal",
                "amount": "100"
            },
            follow_redirects=True
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(db.get_all_expenses()), 1)

    def test_missing_fields(self):
        response = self.client.post(
            "/add",
            data={
                "date": "2026-12-23",
                "category": "",
                "description": "Test",
                "amount": "100"
            },
            follow_redirects=True
        )

        self.assertIn(b"All fields are required.", response.data)
        self.assertEqual(len(db.get_all_expenses()), 0)

    def test_negative_amount(self):
        response = self.client.post(
            "/add",
            data={
                "date": "2026-12-23",
                "category": "Food",
                "description": "Negative Test",
                "amount": "-50"
            },
            follow_redirects=True
        )

        self.assertIn(b"Amount cannot be negative.", response.data)
        self.assertEqual(len(db.get_all_expenses()), 0)


if __name__ == "__main__":
    unittest.main()
