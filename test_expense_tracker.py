"""
Simple unit tests for ExpenseTracker.
Run with: python -m unittest test_expense_tracker.py
"""

import os
import unittest
from expense_tracker import ExpenseTracker


TEST_FILE = "test_expenses.json"


class TestExpenseTracker(unittest.TestCase):

    def setUp(self):
        if os.path.exists(TEST_FILE):
            os.remove(TEST_FILE)
        self.tracker = ExpenseTracker(data_file=TEST_FILE)

    def tearDown(self):
        if os.path.exists(TEST_FILE):
            os.remove(TEST_FILE)

    def test_add_expense(self):
        e = self.tracker.add_expense("food", 25.5, "Lunch")
        self.assertEqual(e.category, "Food")
        self.assertEqual(e.amount, 25.5)
        self.assertEqual(len(self.tracker.list_expenses()), 1)

    def test_add_expense_invalid_amount(self):
        with self.assertRaises(ValueError):
            self.tracker.add_expense("Food", -5)

    def test_add_expense_empty_category(self):
        with self.assertRaises(ValueError):
            self.tracker.add_expense("   ", 10)

    def test_total_spent(self):
        self.tracker.add_expense("Food", 10)
        self.tracker.add_expense("Travel", 20)
        self.assertEqual(self.tracker.total_spent(), 30)

    def test_spending_by_category(self):
        self.tracker.add_expense("Food", 10)
        self.tracker.add_expense("Food", 5)
        self.tracker.add_expense("Travel", 20)
        summary = self.tracker.spending_by_category()
        self.assertEqual(summary["Food"], 15)
        self.assertEqual(summary["Travel"], 20)

    def test_delete_expense(self):
        e = self.tracker.add_expense("Food", 10)
        self.assertTrue(self.tracker.delete_expense(e.id))
        self.assertEqual(len(self.tracker.list_expenses()), 0)

    def test_delete_nonexistent_expense(self):
        self.assertFalse(self.tracker.delete_expense(999))

    def test_persistence(self):
        self.tracker.add_expense("Food", 12.34)
        reloaded = ExpenseTracker(data_file=TEST_FILE)
        self.assertEqual(len(reloaded.list_expenses()), 1)
        self.assertEqual(reloaded.total_spent(), 12.34)


if __name__ == "__main__":
    unittest.main()
