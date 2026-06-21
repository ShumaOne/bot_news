import sqlite3

def init_db(db_path: str):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.executescript('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            telegram_id INTEGER UNIQUE NOT NULL,
            role TEXT NOT NULL DEFAULT 'editor',  -- 'editor', 'admin'
            name TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            author_id INTEGER REFERENCES users(id),
            text TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'draft',  -- 'draft','checking','needs_fix','waiting_approval','approved','published','rejected','error'
            preview_message_id INTEGER,
            group_message_id INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            published_at TIMESTAMP,
            validation_notes TEXT
        );

        CREATE TABLE IF NOT EXISTS news_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            post_id INTEGER REFERENCES posts(id),
            raw_text TEXT,
            title TEXT,
            event_date TEXT,
            place TEXT,
            source_link TEXT,
            validation_status TEXT,      -- 'ready', 'needs_fix', 'rejected'
            validation_notes TEXT
        );

        CREATE TABLE IF NOT EXISTS approvals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            post_id INTEGER REFERENCES posts(id),
            admin_id INTEGER REFERENCES users(id),
            decision TEXT,               -- 'approved', 'rejected', 'needs_revision', 'edit'
            comment TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    ''')
    conn.commit()
    conn.close()