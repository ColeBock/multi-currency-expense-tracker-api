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


def get_all_expenses() -> list[sqlite3.Row]:
    connection = get_connection()

    try:
        cursor = connection.execute("SELECT * FROM expenses ORDER BY id DESC")

        return cursor.fetchall()

    finally:
        connection.close()


def get_expense_by_id(expense_id: int) -> sqlite3.Row | None:
    connection = get_connection()

    try:
        cursor = connection.execute(
            "SELECT * FROM expenses WHERE id = ?", (expense_id,)
        )

        return cursor.fetchone()

    finally:
        connection.close()


def update_expense(
    expense_id: int,
    description: str,
    amount: int,
    currency: str,
    exchange_rate: str,
    amount_zar: int,
    category: str,
) -> bool:
    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            UPDATE expenses
            SET description = ?,
                amount = ?,
                currency = ?,
                exchange_rate = ?,
                amount_zar = ?,
                category = ?
            WHERE id = ?
            """,
            (
                description,
                amount,
                currency,
                exchange_rate,
                amount_zar,
                category,
                expense_id,
            ),
        )

        connection.commit()

        return cursor.rowcount > 0

    finally:
        connection.close()


def delete_expense(expense_id: int) -> bool:
    connection = get_connection()

    try:
        cursor = connection.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))

        connection.commit()

        return cursor.rowcount > 0

    finally:
        connection.close()


def main() -> None:
    init_db()

    expenses = get_all_expenses()

    for expense in expenses:
        print(dict(expense))


if __name__ == "__main__":
    main()
