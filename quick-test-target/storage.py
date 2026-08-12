from __future__ import annotations

import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "users.db"
PUBLIC_DIRECTORY = BASE_DIR / "public"


def initialize_database() -> None:
    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.execute(
            "CREATE TABLE IF NOT EXISTS users ("
            "id INTEGER PRIMARY KEY, username TEXT, role TEXT)"
        )
        connection.execute("DELETE FROM users")
        connection.executemany(
            "INSERT INTO users (username, role) VALUES (?, ?)",
            [("alice", "user"), ("bob", "admin")],
        )
        connection.commit()


def search_users(username: str) -> list[dict[str, object]]:
    query = (
        "SELECT id, username, role FROM users "
        f"WHERE username = '{username}'"
    )
    with sqlite3.connect(DATABASE_PATH) as connection:
        rows = connection.execute(query).fetchall()
    return [
        {"id": row[0], "username": row[1], "role": row[2]}
        for row in rows
    ]


def read_public_file(filename: str) -> str:
    requested_path = PUBLIC_DIRECTORY / filename
    return requested_path.read_text(encoding="utf-8")
