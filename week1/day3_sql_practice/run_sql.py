"""Helper script to execute schema.sql and test queries using built-in sqlite3.

Usage:
    python run_sql.py
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).parent
DB_PATH = BASE_DIR / "practice.db"
SCHEMA_PATH = BASE_DIR / "schema.sql"
QUERIES_PATH = BASE_DIR / "queries.sql"


def reset_and_load_schema(conn: sqlite3.Connection) -> None:
    """Drop existing tables if needed and execute schema.sql."""
    conn.execute("PRAGMA foreign_keys = ON;")
    schema_sql = SCHEMA_PATH.read_text(encoding="utf-8")
    if "CREATE TABLE" not in schema_sql.upper():
        print("schema.sql has no CREATE TABLE statements yet. Add your schema first!")
        return
    conn.executescript(schema_sql)
    conn.commit()
    print(f"Loaded schema into {DB_PATH.name}")


def run_query_file(conn: sqlite3.Connection) -> None:
    """Run each semicolon-separated statement in queries.sql and print results."""
    queries_sql = QUERIES_PATH.read_text(encoding="utf-8")
    statements = [s.strip() for s in queries_sql.split(";") if s.strip()]

    executed = 0
    for stmt in statements:
        # Skip comment-only chunks
        lines = [line for line in stmt.splitlines() if not line.strip().startswith("--")]
        if not any(line.strip() for line in lines):
            continue

        executed += 1
        print(f"\n--- Query {executed} ---")
        print(stmt)
        cursor = conn.execute(stmt)
        if cursor.description:
            headers = [desc[0] for desc in cursor.description]
            print(" | ".join(headers))
            for row in cursor.fetchall():
                print(" | ".join(str(val) for val in row))
        else:
            conn.commit()
            print(f"Rows affected: {cursor.rowcount}")

    if executed == 0:
        print("No SQL queries found in queries.sql yet.")


def main() -> None:
    if DB_PATH.exists():
        DB_PATH.unlink()  # Start fresh on each run

    with sqlite3.connect(DB_PATH) as conn:
        reset_and_load_schema(conn)
        run_query_file(conn)


if __name__ == "__main__":
    main()
