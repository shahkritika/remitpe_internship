"""Week 1, Day 1 — Python Core Self-Assessment Exercises.

Instructions:
- Replace each `pass` with your own implementation.
- Handle edge cases thoughtfully.
- Run this file with: python exercises.py
"""

from __future__ import annotations


def word_frequency(sentence: str) -> dict[str, int]:
    """Count occurrences of each word in a sentence.

    Requirements:
    - Case-insensitive ("Hello" and "hello" count as the same word).
    - Ignore basic punctuation: . , ! ? ; : " ' ( )
    - Return an empty dict for empty/whitespace-only strings.

    Example:
        word_frequency("Hello, hello world!") -> {"hello": 2, "world": 1}
    """
    # TODO: Implement this function
    pass


def deduplicate_preserve_order(items: list) -> list:
    """Return a new list with duplicates removed, preserving first-seen order.

    Requirements:
    - Do not mutate the original input list.
    - Handle empty lists.

    Example:
        deduplicate_preserve_order([3, 1, 2, 1, 3, 4]) -> [3, 1, 2, 4]
    """
    # TODO: Implement this function
    pass


def second_largest(numbers: list[int | float]) -> int | float | None:
    """Return the second largest *unique* number in the list.

    Requirements:
    - Return None if there is no second largest unique number
      (e.g., empty list, single element, or all values equal).
    - Handle negative numbers properly.

    Example:
        second_largest([10, 20, 20, 5]) -> 10
        second_largest([5, 5, 5]) -> None
    """
    # TODO: Implement this function
    pass


def summarize_grades(student_scores: dict[str, list[float]]) -> dict:
    """Compute per-student averages, letter grades, and the top performer.

    Grading scale:
        90+ -> "A"
        80-89.99 -> "B"
        70-79.99 -> "C"
        60-69.99 -> "D"
        <60 -> "F"

    Return format:
        {
            "students": {
                "Alice": {"average": 91.5, "grade": "A"},
                ...
            },
            "top_performer": "Alice"  # or None if input dict is empty
        }

    Edge case:
    - If a student has an empty list of scores, treat their average as 0.0 (grade "F").
    """
    # TODO: Implement this function
    pass


def validate_password(password: str) -> list[str]:
    """Validate a password and return a list of failed rules.

    Rules:
    - At least 8 characters long
    - Contains at least one uppercase letter
    - Contains at least one lowercase letter
    - Contains at least one digit

    Return:
    - An empty list [] if the password is valid.
    - Otherwise, a list of clear messages describing each failed rule.
    """
    # TODO: Implement this function
    pass


if __name__ == "__main__":
    # Add your own test cases here too (including edge cases!).
    print("1. word_frequency:", word_frequency("Hello, hello world! Python is fun."))
    print("2. deduplicate_preserve_order:", deduplicate_preserve_order([3, 1, 2, 1, 3, 4]))
    print("3. second_largest:", second_largest([10, 20, 20, 5]))
    print("   second_largest (all equal):", second_largest([5, 5, 5]))
    print(
        "4. summarize_grades:",
        summarize_grades({"Alice": [95, 88, 92], "Bob": [70, 75, 80], "Cara": []}),
    )
    print("5. validate_password (weak):", validate_password("abc"))
    print("   validate_password (strong):", validate_password("StrongPass1"))
