"""
Personal Expense Tracker
-------------------------
A command-line application to record, categorize, view, and analyze
personal expenses. Data is persisted locally in a JSON file so records
survive between runs.

Author: <Your Name>
"""

import json
import os
from datetime import datetime
from dataclasses import dataclass, asdict, field


DATA_FILE = "expenses.json"


@dataclass
class Expense:
    """Represents a single expense record."""
    id: int
    date: str
    category: str
    amount: float
    description: str = ""

    def to_dict(self):
        return asdict(self)


class ExpenseTracker:
    """Handles all business logic: storage, retrieval, and reporting."""

    def __init__(self, data_file: str = DATA_FILE):
        self.data_file = data_file
        self.expenses = []
        self._next_id = 1
        self._load()

    # ---------- Persistence ----------

    def _load(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, "r") as f:
                    raw = json.load(f)
                    self.expenses = [Expense(**item) for item in raw]
                    if self.expenses:
                        self._next_id = max(e.id for e in self.expenses) + 1
            except (json.JSONDecodeError, TypeError) as e:
                print(f"Warning: could not read existing data file ({e}). Starting fresh.")
                self.expenses = []

    def _save(self):
        with open(self.data_file, "w") as f:
            json.dump([e.to_dict() for e in self.expenses], f, indent=2)

    # ---------- Core operations ----------

    def add_expense(self, category: str, amount: float, description: str = "", date: str = None):
        if amount <= 0:
            raise ValueError("Amount must be a positive number.")
        if not category.strip():
            raise ValueError("Category cannot be empty.")

        expense = Expense(
            id=self._next_id,
            date=date or datetime.now().strftime("%Y-%m-%d"),
            category=category.strip().title(),
            amount=round(amount, 2),
            description=description.strip(),
        )
        self.expenses.append(expense)
        self._next_id += 1
        self._save()
        return expense

    def delete_expense(self, expense_id: int) -> bool:
        before = len(self.expenses)
        self.expenses = [e for e in self.expenses if e.id != expense_id]
        if len(self.expenses) < before:
            self._save()
            return True
        return False

    def list_expenses(self):
        return sorted(self.expenses, key=lambda e: e.date)

    def total_spent(self):
        return round(sum(e.amount for e in self.expenses), 2)

    def spending_by_category(self):
        summary = {}
        for e in self.expenses:
            summary[e.category] = round(summary.get(e.category, 0) + e.amount, 2)
        return dict(sorted(summary.items(), key=lambda x: x[1], reverse=True))

    def filter_by_category(self, category: str):
        return [e for e in self.expenses if e.category.lower() == category.lower()]

    def filter_by_month(self, year: int, month: int):
        prefix = f"{year:04d}-{month:02d}"
        return [e for e in self.expenses if e.date.startswith(prefix)]


# ---------------- CLI ----------------

def print_menu():
    print("\n===== Personal Expense Tracker =====")
    print("1. Add expense")
    print("2. View all expenses")
    print("3. View total spent")
    print("4. View spending by category")
    print("5. Delete an expense")
    print("6. Exit")


def prompt_float(prompt_text):
    while True:
        try:
            return float(input(prompt_text))
        except ValueError:
            print("Please enter a valid number.")


def main():
    tracker = ExpenseTracker()

    while True:
        print_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            category = input("Category (e.g. Food, Rent, Travel): ")
            amount = prompt_float("Amount: ")
            description = input("Description (optional): ")
            try:
                expense = tracker.add_expense(category, amount, description)
                print(f"Added: #{expense.id} | {expense.date} | {expense.category} | ${expense.amount}")
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == "2":
            expenses = tracker.list_expenses()
            if not expenses:
                print("No expenses recorded yet.")
            for e in expenses:
                print(f"#{e.id} | {e.date} | {e.category:15} | ${e.amount:>8.2f} | {e.description}")

        elif choice == "3":
            print(f"Total spent: ${tracker.total_spent()}")

        elif choice == "4":
            summary = tracker.spending_by_category()
            if not summary:
                print("No data yet.")
            for cat, amt in summary.items():
                print(f"{cat:15}: ${amt:.2f}")

        elif choice == "5":
            try:
                expense_id = int(input("Enter expense ID to delete: "))
                if tracker.delete_expense(expense_id):
                    print("Expense deleted.")
                else:
                    print("No expense found with that ID.")
            except ValueError:
                print("Please enter a valid numeric ID.")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid option, please choose 1-6.")


if __name__ == "__main__":
    main()
