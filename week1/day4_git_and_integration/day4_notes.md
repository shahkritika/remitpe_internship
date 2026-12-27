# Day 4 Notes — Git Workflow & Python + SQL Integration

## Work Done
- Set up `week1/day4_git_and_integration/` with `README.md`, `db_manager.py`, and `conflict_practice.txt`.
- Practised the Git workflow: branching, merging branches, resolving a merge conflict in `conflict_practice.txt`, organizing README documentation, and raising a Pull Request (PR).
- Connected Python OOP with SQLite in `db_manager.py` (`ExpenseDB` class) to perform CRUD operations (`add_expense`, `list_expenses`, `update_note`, `delete_expense`) and category totals using `GROUP BY`.

## What I Learned
- **Git merging & conflicts:** How conflict markers (`<<<<<<<`, `=======`, `>>>>>>>`) work, how to resolve them cleanly, and why feature branches + PRs keep `main` clean.
- **Parameterized SQL queries:** Using `?` placeholders instead of f-strings prevents SQL injection and handles special characters safely.
- **Combining Python, OOP, and SQL:** Keeping database queries inside a dedicated class (`ExpenseDB`) separates data storage from application logic and prepares for FastAPI + SQLAlchemy in Week 2.
- **SQLite row handling:** Setting `conn.row_factory = sqlite3.Row` makes it easy to convert database rows into dictionaries.

## To Revise / Ask Mentor
- *(Add any specific Git conflict or SQLite issue you want to discuss with your mentor.)*
