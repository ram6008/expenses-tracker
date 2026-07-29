# Personal Expense Tracker

A command-line Python application to record, categorize, and analyze personal expenses, with data persisted locally in JSON.

## Features
- Add expenses with category, amount, description, and date
- View all recorded expenses, sorted by date
- View total spending and a breakdown by category
- Delete expenses by ID
- Input validation (positive amounts, non-empty categories)
- Data persists between sessions via `expenses.json`
- Unit tested with Python's built-in `unittest` framework

## Tech / Concepts Used
- Object-oriented design (`Expense` dataclass + `ExpenseTracker` class separating data from logic)
- File I/O and JSON serialization
- Error handling for invalid input and corrupted data files
- Unit testing (8 test cases covering core functionality)

## How to Run
```bash
python expense_tracker.py
```

## How to Run Tests
```bash
python -m unittest test_expense_tracker.py -v
```

## Example
```
===== Personal Expense Tracker =====
1. Add expense
2. View all expenses
3. View total spent
4. View spending by category
5. Delete an expense
6. Exit
Choose an option (1-6): 1
Category (e.g. Food, Rent, Travel): Food
Amount: 25.50
Description (optional): Lunch
Added: #1 | 2026-07-29 | Food | $25.5
```

## Project Structure
```
expense-tracker/
├── expense_tracker.py       # Main application (models, logic, CLI)
├── test_expense_tracker.py  # Unit tests
└── README.md
```
