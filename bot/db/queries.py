import sqlite3
from config import DATABASE_PATH

def get_connection():
    return sqlite3.connect(DATABASE_PATH)

def add_user(telegram_id: int, role: str, name: str):
    with get_connection() as conn:
        conn.execute(
            "INSERT OR IGNORE INTO users (telegram_id, role, name) VALUES (?, ?, ?)",
            (telegram_id, role, name)
        )

def get_user_by_telegram_id(telegram_id: int):
    with get_connection() as conn:
        cur = conn.execute(
            "SELECT id, telegram_id, role, name FROM users WHERE telegram_id = ?",
            (telegram_id,)
        )
        row = cur.fetchone()
        if row:
            return dict(zip(["id", "telegram_id", "role", "name"], row))
        return None

def create_post(author_id: int, text: str):
    with get_connection() as conn:
        cur = conn.execute(
            "INSERT INTO posts (author_id, text, status) VALUES (?, ?, 'draft')",
            (author_id, text)
        )
        return cur.lastrowid

def update_post_status(post_id: int, status: str, **kwargs):
    # kwargs может содержать group_message_id, published_at и т.д.
    with get_connection() as conn:
        conn.execute(
            "UPDATE posts SET status = ? WHERE id = ?",
            (status, post_id)
        )

def get_post_by_id(post_id: int):
    with get_connection() as conn:
        cur = conn.execute("SELECT * FROM posts WHERE id = ?", (post_id,))
        row = cur.fetchone()
        if row:
            cols = [desc[0] for desc in cur.description]
            return dict(zip(cols, row))
        return None

def add_approval(post_id: int, admin_id: int, decision: str, comment: str = ""):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO approvals (post_id, admin_id, decision, comment) VALUES (?, ?, ?, ?)",
            (post_id, admin_id, decision, comment)
        )