import sqlite3
from backend.config import DATABASE_NAME
# To Establish connection with DB
def get_db():
    conn = sqlite3.connect(DATABASE_NAME)
    conn.row_factory = sqlite3.Row
    return conn
# To intilize DB
def init_db():
    conn = get_db()

    conn.execute("""
    CREATE TABLE IF NOT EXISTS evaluations(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        resume_name TEXT,
        ats_score INTEGER,
        role_match INTEGER,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()