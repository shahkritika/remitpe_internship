# Day 3 Notes — SQL & Relational Databases

## Work Done
- Set up `week1/day3_sql_practice/` with `schema.sql`, `queries.sql`, and a SQLite runner (`run_sql.py`).
- Designed normalized relational tables (`users`, `categories`, `expenses`) with primary keys, foreign keys, `NOT NULL`, `UNIQUE`, and `CHECK` constraints, plus sample data.
- Practised writing SQL queries in `queries.sql` covering:
  - Filtering & sorting (`SELECT`, `WHERE`, `LIKE`, `ORDER BY`)
  - Modifying data safely (`UPDATE` and `DELETE` with `WHERE`)
  - Combining tables (`INNER JOIN` vs. `LEFT JOIN`)
  - Aggregating data (`COUNT`, `SUM`, `AVG`, `GROUP BY`, `HAVING`)
  - Filtering with subqueries (above-average expenses and unused categories/users)

## What I Learned
- **Relational design:** Splitting data into separate tables linked by primary keys (PK) and foreign keys (FK) avoids duplicate data and keeps updates consistent.
- **Constraints:** `NOT NULL`, `UNIQUE`, `CHECK`, and foreign keys enforce data integrity at the database level.
- **JOINs:** `INNER JOIN` returns only matching rows across tables, while `LEFT JOIN` keeps all rows from the left table (useful for finding users or categories with zero expenses).
- **GROUP BY vs. HAVING:** `WHERE` filters individual rows before grouping, while `HAVING` filters grouped/aggregated results.
- **Subqueries:** Nested queries let you compare rows against computed values (like the overall average) or find records missing from another table.


