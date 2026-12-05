
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "chat_history.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def initialize_database():

    with get_connection() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL DEFAULT 'New Chat',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                conversation_id INTEGER NOT NULL,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                image_data BLOB,
                image_name TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY (conversation_id)
                REFERENCES conversations(id)
                ON DELETE CASCADE
            )
        """)

        # Upgrade existing databases without deleting old chats
        columns = [
            row["name"]
            for row in conn.execute(
                "PRAGMA table_info(messages)"
            ).fetchall()
        ]

        if "image_data" not in columns:
            conn.execute(
                "ALTER TABLE messages ADD COLUMN image_data BLOB"
            )

        if "image_name" not in columns:
            conn.execute(
                "ALTER TABLE messages ADD COLUMN image_name TEXT"
            )


def create_conversation(title="New Chat"):

    with get_connection() as conn:

        cursor = conn.execute(
            "INSERT INTO conversations (title) VALUES (?)",
            (title,)
        )

        return cursor.lastrowid


def save_message(
    conversation_id,
    role,
    content,
    image_data=None,
    image_name=None
):

    with get_connection() as conn:

        conn.execute("""
            INSERT INTO messages
            (conversation_id, role, content, image_data, image_name)
            VALUES (?, ?, ?, ?, ?)
        """, (
            conversation_id,
            role,
            content,
            image_data,
            image_name
        ))

        conn.execute("""
            UPDATE conversations
            SET updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
        """, (conversation_id,))
def get_all_conversations():

    with get_connection() as conn:

        return conn.execute("""
            SELECT c.*
            FROM conversations c
            WHERE EXISTS (
                SELECT 1
                FROM messages m
                WHERE m.conversation_id = c.id
            )
            ORDER BY c.updated_at DESC
        """).fetchall()


def get_messages(conversation_id):

    with get_connection() as conn:

        return conn.execute("""
            SELECT role, content, image_data, image_name, created_at
            FROM messages
            WHERE conversation_id = ?
            ORDER BY id ASC
        """, (conversation_id,)).fetchall()


def update_conversation_title(conversation_id, title):

    with get_connection() as conn:

        conn.execute("""
            UPDATE conversations
            SET title = ?, updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
        """, (title, conversation_id))
