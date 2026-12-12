
import sqlite3
import os


# Database file path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "schememitra.db")

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def create_tables():
    conn = get_db_connection()

    # Users Table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            mobile TEXT NOT NULL,
            password TEXT NOT NULL
        )
    """)

    # Check whether mobile column exists
    columns = [row["name"] for row in conn.execute(
        "PRAGMA table_info(users)"
    )]

    if "mobile" not in columns:
        conn.execute("ALTER TABLE users ADD COLUMN mobile TEXT")

    # User Profile Table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS user_profiles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER UNIQUE,
            full_name TEXT NOT NULL,
            age INTEGER NOT NULL,
            income REAL NOT NULL,
            education TEXT NOT NULL,
            occupation TEXT NOT NULL,
            state TEXT NOT NULL,
            gender TEXT NOT NULL,
            category TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    # Government Schemes Table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS schemes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT NOT NULL,
            about TEXT,
            benefits TEXT,
            eligibility TEXT,
            documents TEXT,
            application_process TEXT,
            official_url TEXT
        )
    """)

    conn.commit()
    conn.close()


if __name__ == "__main__":
    create_tables()
    print("SchemeMitra Database Created Successfully!")
    print("Database Location:", DB_PATH)
