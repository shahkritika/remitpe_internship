-- Week 1, Day 3 — Schema Design & Sample Data
-- Goal: Design tables without unnecessary duplication using
-- primary keys (PK), foreign keys (FK), and constraints.
-- Note: SQLite requires PRAGMA foreign_keys = ON; (run_sql.py enables it).

-- TODO 1: Create `users` table
-- Columns:
--   id         INTEGER PRIMARY KEY AUTOINCREMENT
--   name       TEXT NOT NULL
--   email      TEXT NOT NULL UNIQUE


-- TODO 2: Create `categories` table
-- Columns:
--   id         INTEGER PRIMARY KEY AUTOINCREMENT
--   name       TEXT NOT NULL UNIQUE


-- TODO 3: Create `expenses` table
-- Columns:
--   id           INTEGER PRIMARY KEY AUTOINCREMENT
--   user_id      INTEGER NOT NULL  (FK -> users.id)
--   category_id  INTEGER NOT NULL  (FK -> categories.id)
--   amount       REAL NOT NULL CHECK (amount > 0)
--   note         TEXT
--   spent_on     TEXT NOT NULL     (format: 'YYYY-MM-DD')


-- TODO 4: Insert sample data
-- - At least 3 users (e.g., Alice, Bob, Cara — leave one user with NO expenses
--   so LEFT JOIN queries are interesting!)
-- - At least 4 categories (e.g., Food, Transport, Bills, Entertainment)
-- - At least 8 expenses across different users, categories, and dates
