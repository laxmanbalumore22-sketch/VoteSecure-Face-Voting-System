import sqlite3

def connect_db():
    return sqlite3.connect("voting.db")

def create_tables():
    conn = connect_db()
    cursor = conn.cursor()

    # USERS TABLE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        voter_id TEXT UNIQUE,
        face_path TEXT,
        voted INTEGER DEFAULT 0
    )
    """)

    # ✅ FIXED VOTES TABLE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS votes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        voter_id TEXT,
        candidate TEXT,
        time TEXT
    )
    """)

    conn.commit()
    conn.close()