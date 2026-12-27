"""Week 1, Day 2 — OOP Core Exercises.

Concepts practised:
- Classes, objects, constructors (__init__)
- Encapsulation (internal state + validation)
- Inheritance (base class & subclasses)
- Polymorphism (same method name, different behavior)

Instructions:
- Replace each `pass` with your own implementation.
- Test edge cases (negative amounts, insufficient funds, invalid dimensions).
- Run with: python oop_exercises.py
"""

from __future__ import annotations

import math


class BankAccount:
    """Base bank account demonstrating encapsulation and validation."""

    def __init__(self, owner: str, initial_balance: float = 0.0) -> None:
        """Initialize owner name and non-negative balance.

        Requirements:
        - Raise ValueError if owner is empty/whitespace or initial_balance < 0.
        - Store balance in a "private" attribute (e.g., self._balance) and
          expose it read-only via a @property named `balance`.
        """
        # TODO: Implement __init__
        pass

    @property
    def balance(self) -> float:
        """Return the current balance (read-only)."""
        # TODO: Return self._balance
        pass

    def deposit(self, amount: float) -> None:
        """Add a positive amount to the account; raise ValueError otherwise."""
        # TODO: Implement deposit
        pass

    def withdraw(self, amount: float) -> None:
        """Subtract a positive amount if funds are sufficient.

        Requirements:
        - Raise ValueError if amount <= 0.
        - Raise ValueError if amount > current balance.
        """
        # TODO: Implement withdraw
        pass

    def __repr__(self) -> str:
        # TODO: Return a clear string representation, e.g. BankAccount(owner='...', balance=100.00)
        return super().__repr__()


class SavingsAccount(BankAccount):
    """Savings account that adds interest."""

    def __init__(
        self, owner: str, initial_balance: float = 0.0, interest_rate: float = 0.05
    ) -> None:
        """Use super().__init__(...) and store interest_rate (validate >= 0)."""
        # TODO: Implement __init__
        pass

    def apply_interest(self) -> float:
        """Apply interest_rate to the balance and return the interest earned."""
        # TODO: Implement apply_interest
        pass


class CheckingAccount(BankAccount):
    """Checking account that allows a limited overdraft."""

    def __init__(
        self, owner: str, initial_balance: float = 0.0, overdraft_limit: float = 100.0
    ) -> None:
        """Use super().__init__(...) and store overdraft_limit (validate >= 0)."""
        # TODO: Implement __init__
        pass

    def withdraw(self, amount: float) -> None:
        """Override withdraw to allow going down to -overdraft_limit."""
        # TODO: Implement withdraw with overdraft rule
        pass


# --- Polymorphism Exercise: Shapes ---


class Shape:
    """Base shape class defining a common interface."""

    def area(self) -> float:
        raise NotImplementedError("Subclasses must implement area().")


class Rectangle(Shape):
    def __init__(self, width: float, height: float) -> None:
        # TODO: Validate positive width/height and store them
        pass

    def area(self) -> float:
        # TODO: Return width * height
        pass


class Circle(Shape):
    def __init__(self, radius: float) -> None:
        # TODO: Validate positive radius and store it
        pass

    def area(self) -> float:
        # TODO: Return math.pi * radius ** 2
        pass


def total_area(shapes: list[Shape]) -> float:
    """Return the combined area of any list of Shape objects."""
    # TODO: Implement using polymorphism (do NOT use isinstance checks!)
    pass


if __name__ == "__main__":
    print("=== OOP Exercises Self-Check ===")
    # Uncomment each block as you finish implementing the classes:

    # acc = SavingsAccount("Kritika", 1000, interest_rate=0.10)
    # acc.deposit(200)
    # earned = acc.apply_interest()
    # print(f"Savings: {acc}, interest earned: {earned:.2f}")

    # chk = CheckingAccount("Kritika", 100, overdraft_limit=50)
    # chk.withdraw(130)
    # print(f"Checking after overdraft: {chk}")

    # shapes: list[Shape] = [Rectangle(4, 5), Circle(3)]
    # print(f"Total area: {total_area(shapes):.2f}")
