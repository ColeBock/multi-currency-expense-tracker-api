import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).resolve().parent.parent / "expenses.db"


def get_connection() -> sqlite3.Connection:
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row

    return connection


def init_db() -> None:
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY,
            description TEXT NOT NULL,
            amount INTEGER NOT NULL,
            currency TEXT NOT NULL,
            exchange_rate TEXT NOT NULL,
            amount_zar INTEGER NOT NULL,
            category TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def inspect_db() -> None:
    connection = get_connection()
    cursor = connection.execute("PRAGMA table_info(expenses)")
    rows = cursor.fetchall()
    for row in rows:
        print(dict(row))

    connection.close()


def insert_expense(
    description: str,
    amount: int,
    currency: str,
    exchange_rate: str,
    amount_zar: int,
    category: str,
) -> int:
    connection = get_connection()

    try:
        cursor = connection.execute(
            "INSERT INTO expenses (description, amount, currency, exchange_rate, amount_zar, category) VALUES (?, ?, ?, ?, ?, ?)",
            (description, amount, currency, exchange_rate, amount_zar, category),
        )
        expense_id = cursor.lastrowid

        connection.commit()

        return expense_id
    finally:
        connection.close()


def main() -> None:
    init_db()
    # inspect_db()

    expense_id = insert_expense(
        "Online course",
        5000,
        "USD",
        "17.50",
        87500,
        "Education"
    )

    print(f"Expense created with ID: {expense_id}")


if __name__ == "__main__":
    main()
