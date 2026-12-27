# Week 1, Day 2 — Git Workflow & OOP / Code Organisation

**Trainee:** Kritika  
**Date:** 2026-12-24  
**Planned Hours:** 8  

## Learning Rule
Write the code and run the Git commands **yourself**. Don't copy-paste solutions—make sure you can explain every class, method, and Git step out loud.

---

## Part 1: Git & GitHub Workflow (2 hrs)
*(Deferred from Day 1 — covers Week 1 `Tools` topic.)*

1. Initialize Git in the root folder (`remitpe_internship`):
   ```powershell
   git init
   git branch -M main
   ```
2. Create a root `.gitignore` (ignore `.venv/`, `__pycache__/`, `*.pyc`, `.env`).
3. Create a root `README.md` describing your 8-week internship repo.
4. Commit your base setup and Day 1 work on `main` (or put Day 1 on a branch and merge it—either works, try branching!):
   ```powershell
   git add .gitignore README.md week1/day1_python_basics
   git commit -m "Add repo setup and Week 1 Day 1 Python basics"
   ```
5. Connect to a new GitHub repository and push:
   ```powershell
   git remote add origin <YOUR_GITHUB_REPO_URL>
   git push -u origin main
   ```
6. Create a new branch for today's OOP work:
   ```powershell
   git checkout -b week1/day2-oop
   ```
7. **Stretch practice (merge conflict):** Edit the same line in a test note on two branches, merge them, read the conflict markers (`<<<<<<<`, `=======`, `>>>>>>>`), resolve it cleanly, and commit.

---

## Part 2: OOP & Code Organisation (5 hrs)
*(Covers Week 1 `Python` topic: classes, constructors, encapsulation, inheritance, polymorphism, and separating code into reusable modules.)*

1. **Core OOP Exercises (`oop_exercises.py`)**
   - `BankAccount` (encapsulation + validation via `@property` or methods)
   - `SavingsAccount` & `CheckingAccount` (inheritance + method overriding / polymorphism)
   - `Shape` → `Rectangle` & `Circle` (polymorphism with a shared `area()` interface)
   - Run `python oop_exercises.py` to test normal and edge cases.
2. **Modular Refactor (`models.py`)**
   - Design `Expense` and `ExpenseManager` classes to model your Day 1 Expense Tracker.
   - Keep **data/business logic** inside `models.py` (no `input()` calls inside the classes!).
   - Optional bonus: create `app.py` in this folder that imports `ExpenseManager` and provides the CLI menu.

---

## Part 3: Commit, PR & Reflection (1 hr)
1. Commit your Day 2 changes on `week1/day2-oop` with clear commit messages.
2. Push the branch and open a **Pull Request (PR)** on GitHub into `main`.
3. Fill in `day2_notes.md`.
