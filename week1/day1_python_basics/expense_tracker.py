"""Week 1, Day 1 — Mini Project: CLI Expense Tracker.

Goal:
Combine variables, loops, lists, dictionaries, functions, and input validation
into a clean, modular command-line program.

Requirements:
1. Add an expense (amount: positive float, category: non-empty string, note: string).
2. View all expenses in a readable format (handle the empty list case).
3. Show total spent overall and total spent per category.
4. Filter and display expenses by category (case-insensitive).
5. Exit cleanly.

Edge cases to handle:
- Non-numeric or negative/zero amount (use try/except ValueError).
- Empty category name.
- Invalid menu choice.
- Viewing/filtering/summarizing when no expenses exist yet.
"""

from __future__ import annotations


def add_expense(expenses: list[dict]) -> None:
    """Prompt the user for amount, category, and note, validate, and append."""
    # TODO: Implement this function
    pass


def view_expenses(expenses: list[dict]) -> None:
    """Print all recorded expenses in a clean format."""
    # TODO: Implement this function
    pass


def show_summary(expenses: list[dict]) -> None:
    """Print the overall total and the total spent per category."""
    # TODO: Implement this function
    pass


def filter_by_category(expenses: list[dict]) -> None:
    """Prompt for a category and print matching expenses (case-insensitive)."""
    # TODO: Implement this function
    pass


def main() -> None:
    expenses: list[dict] = []

    while True:
        print("\n=== Expense Tracker ===")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Show summary (overall & by category)")
        print("4. Filter by category")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_summary(expenses)
        elif choice == "4":
            filter_by_category(expenses)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
