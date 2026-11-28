import sqlite3
from pathlib import Path
from werkzeug.security import generate_password_hash, check_password_hash

DB_PATH = Path(__file__).with_name("dark_hackers.db")

def connect():
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    return db

def init_db():
    with connect() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE COLLATE NOCASE,
                password_hash TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        db.execute("""
            CREATE TABLE IF NOT EXISTS lesson_progress (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                section TEXT NOT NULL,
                lesson_id INTEGER NOT NULL,
                completed INTEGER DEFAULT 0,
                score INTEGER,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(user_id, section, lesson_id),
                FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)

def create_user(username, password):
    password_hash = generate_password_hash(password)
    with connect() as db:
        cursor = db.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            (username, password_hash)
        )
        return cursor.lastrowid

def authenticate_user(username, password):
    with connect() as db:
        user = db.execute(
            "SELECT * FROM users WHERE username = ?",
            (username,)
        ).fetchone()

    if user and check_password_hash(user["password_hash"], password):
        return user
    return None

def get_user(user_id):
    with connect() as db:
        return db.execute(
            "SELECT id, username, created_at FROM users WHERE id = ?",
            (user_id,)
        ).fetchone()

def get_progress(user_id):
    with connect() as db:
        return db.execute(
            """SELECT section, lesson_id, completed, score, updated_at
               FROM lesson_progress WHERE user_id = ?
               ORDER BY updated_at DESC""",
            (user_id,)
        ).fetchall()

def save_progress(user_id, section, lesson_id, completed=None, score=None):
    with connect() as db:
        db.execute("""
            INSERT INTO lesson_progress
                (user_id, section, lesson_id, completed, score)
            VALUES (?, ?, ?, ?, ?)
            ON CONFLICT(user_id, section, lesson_id)
            DO UPDATE SET
                completed = CASE
                    WHEN excluded.completed = 1 THEN 1
                    ELSE lesson_progress.completed
                END,
                score = COALESCE(excluded.score, lesson_progress.score),
                updated_at = CURRENT_TIMESTAMP
        """, (
            user_id, section, lesson_id,
            int(bool(completed)) if completed is not None else 0,
            score
        ))


def init_admin_db():
    with connect() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS admins (
                user_id INTEGER PRIMARY KEY,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)


def is_admin(user_id):
    with connect() as db:
        row = db.execute(
            "SELECT 1 FROM admins WHERE user_id = ?",
            (user_id,)
        ).fetchone()
        return row is not None


def promote_admin(username):
    with connect() as db:
        user = db.execute(
            "SELECT id FROM users WHERE username = ?",
            (username,)
        ).fetchone()
        if not user:
            return False
        db.execute(
            "INSERT OR IGNORE INTO admins (user_id) VALUES (?)",
            (user["id"],)
        )
        return True


def get_all_users():
    with connect() as db:
        return db.execute("""
            SELECT u.id, u.username, u.created_at,
                   COUNT(p.id) AS lessons_completed
            FROM users u
            LEFT JOIN lesson_progress p
                ON p.user_id = u.id AND p.completed = 1
            GROUP BY u.id
            ORDER BY u.created_at DESC
        """).fetchall()
