"""Week 1, Day 2 — Modular OOP Refactor: Expense Tracker Models.

Goal:
Separate business logic/data from user input (CLI).
Do NOT call input() or print() inside Expense or ExpenseManager.
"""

from __future__ import annotations


class Expense:
    """Represents a single expense record."""

    def __init__(self, amount: float, category: str, note: str = "") -> None:
        """Validate and store amount (> 0), category (non-empty), and note."""
        # TODO: Implement validation and attributes
        pass

    def to_dict(self) -> dict:
        """Return this expense as a plain dictionary."""
        # TODO: Return {"amount": ..., "category": ..., "note": ...}
        pass

    def __repr__(self) -> str:
        # TODO: Return a readable representation
        return super().__repr__()


class ExpenseManager:
    """Manages a collection of Expense objects."""

    def __init__(self) -> None:
        # TODO: Initialize internal list of Expense objects
        pass

    def add(self, amount: float, category: str, note: str = "") -> Expense:
        """Create an Expense, store it, and return it."""
        # TODO: Implement add
        pass

    def list_all(self) -> list[Expense]:
        """Return a copy of all stored expenses."""
        # TODO: Implement list_all
        pass

    def filter_by_category(self, category: str) -> list[Expense]:
        """Return expenses matching category (case-insensitive)."""
        # TODO: Implement filter_by_category
        pass

    def total(self) -> float:
        """Return total amount across all expenses."""
        # TODO: Implement total
        pass

    def total_by_category(self) -> dict[str, float]:
        """Return a dict mapping each normalized category to its total amount."""
        # TODO: Implement total_by_category
        pass


if __name__ == "__main__":
    # Quick sanity check once implemented:
    print("Implement Expense and ExpenseManager, then add test calls here.")
