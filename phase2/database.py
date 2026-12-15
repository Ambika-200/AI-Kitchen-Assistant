import sqlite3
from pathlib import Path
from datetime import datetime

DB_PATH = Path(__file__).with_name("phase2_chat.db")


def get_connection():
    return sqlite3.connect(DB_PATH)


def initialize_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS chat_messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT NOT NULL,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)


def save_message(session_id, role, content):
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO chat_messages
            (session_id, role, content, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (session_id, role, content, datetime.now().isoformat())
        )


def get_messages(session_id):
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT role, content
            FROM chat_messages
            WHERE session_id = ?
            ORDER BY id
            """,
            (session_id,)
        ).fetchall()

    return [
        {"role": role, "content": content}
        for role, content in rows
    ]


def clear_messages(session_id):
    with get_connection() as conn:
        conn.execute(
            "DELETE FROM chat_messages WHERE session_id = ?",
            (session_id,)
        )
