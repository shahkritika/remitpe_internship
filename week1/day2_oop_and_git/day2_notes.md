# Day 2 Notes — Git Workflow & OOP

## Work Done
- Initialized Git in the internship repository, renamed the default branch to `main`, and added a `.gitignore` file.
- Staged, committed, and pushed the Day 1 Python work to GitHub.
- Created a separate branch (`week1/day2-oop`) for Day 2 tasks.
- Shortened `week1/day1_python_basics/README.md` to keep documentation concise and clear.
- Worked on OOP exercises in `oop_exercises.py` (`BankAccount`, `SavingsAccount`, `CheckingAccount`, `Shape`, `Rectangle`, `Circle`, `total_area`).
- Started refactoring the Expense Tracker logic into reusable classes (`Expense` and `ExpenseManager`) in `models.py`.

## What I Learned
- **Git & GitHub:** How `git init`, `git add`, `git commit`, `git remote add`, `git push`, and feature branches work, and why `.gitignore` keeps unwanted files out of a repo.
- **OOP basics:** How classes and `__init__` constructors group data and behavior together.
- **Encapsulation:** Using private attributes (`_balance`) and `@property` with validation to protect object state.
- **Inheritance & Polymorphism:** Reusing logic with `super()`, overriding methods in subclasses, and calling the same method (`area()`) across different object types without `isinstance` checks.
- **Code organisation:** Separating data/business logic (`models.py`) from CLI input/output makes code cleaner and easier to reuse later in a backend API.

## Issue Hit & Fix
- **Issue:** Pasted `week1/day1_python_basics` by itself in PowerShell, causing a "not recognized" error.
- **Fix:** Ran the full `git add` command cleanly with each path (`git add .gitignore`, `git add week1/day1_python_basics`).
