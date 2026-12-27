"""Week 1, Day 4 — Connecting Python with SQLite (Parameterized Queries).

Goal:
Combine Week 1 Python, OOP, and SQL skills by managing expenses stored in a
real SQLite database file instead of an in-memory list.

Important rule:
Always use parameterized queries (with `?` placeholders), NOT f-strings,
when passing user values into SQL statements.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "expenses_app.db"


class ExpenseDB:
    """Handles SQLite CRUD operations for expenses."""

    def __init__(self, db_path: Path = DB_PATH) -> None:
        self.db_path = db_path
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn

    def _init_db(self) -> None:
        """Create the expenses table if it does not already exist.

        Suggested columns:
        - id       INTEGER PRIMARY KEY AUTOINCREMENT
        - category TEXT NOT NULL
        - amount   REAL NOT NULL CHECK (amount > 0)
        - note     TEXT DEFAULT ''
        - spent_on TEXT NOT NULL
        """
        # TODO: Execute CREATE TABLE IF NOT EXISTS expenses (...)
        pass

    def add_expense(
        self, category: str, amount: float, spent_on: str, note: str = ""
    ) -> int:
        """Validate inputs, insert a row using `?` placeholders, and return new id."""
        # TODO: Implement add_expense
        pass

    def list_expenses(self) -> list[dict]:
        """Return all expenses ordered by spent_on DESC as a list of dicts."""
        # TODO: Implement list_expenses
        pass

    def update_note(self, expense_id: int, new_note: str) -> bool:
        """Update the note for one expense. Return True if a row was updated."""
        # TODO: Implement update_note
        pass

    def delete_expense(self, expense_id: int) -> bool:
        """Delete one expense by id. Return True if a row was deleted."""
        # TODO: Implement delete_expense
        pass

    def total_by_category(self) -> dict[str, float]:
        """Return total amount spent per category using SQL GROUP BY."""
        # TODO: Implement total_by_category
        pass


if __name__ == "__main__":
    db = ExpenseDB()
    print("Database initialized at:", db.db_path.name)
    # TODO: Add test calls below to verify add, list, update, delete, and summary.
