import sqlite3


def create_database(connection: sqlite3.Connection) -> None:
    connection.execute(
        "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, email TEXT NOT NULL, name TEXT NOT NULL)"
    )
    connection.commit()


def add_user(connection: sqlite3.Connection, email: str, name: str) -> None:
    connection.execute(
        "INSERT INTO users (email, name) VALUES (?, ?)",
        (email, name),
    )
    connection.commit()


def find_user_by_email(connection: sqlite3.Connection, email: str) -> dict[str, object] | None:
    row = connection.execute(
        "SELECT id, email, name FROM users WHERE email = ?",
        (email,),
    ).fetchone()
    if row is None:
        return None
    return {"id": row[0], "email": row[1], "name": row[2]}
