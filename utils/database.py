
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "nextskill.db"

def create_table():
    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS profiles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            education TEXT,
            interest TEXT,
            experience TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_profile(name, email, education, interest, experience):
    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO profiles
        (name, email, education, interest, experience)
        VALUES (?, ?, ?, ?, ?)
    """, (name, email, education, interest, experience))

    conn.commit()
    conn.close()
def create_progress_table():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS learning_progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            job_title TEXT,
            skill TEXT,
            completed INTEGER DEFAULT 0
        )
    """)

    conn.commit()
    conn.close()

def save_learning_progress(job_title, skill, completed):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO learning_progress (job_title, skill, completed)
        VALUES (?, ?, ?)
    """, (job_title, skill, completed))

    conn.commit()
    conn.close()


def update_learning_progress(job_title, skill, completed):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE learning_progress
        SET completed = ?
        WHERE job_title = ? AND skill = ?
    """, (completed, job_title, skill))

    conn.commit()
    conn.close()


def set_learning_progress(job_title, skill, completed):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id FROM learning_progress
        WHERE job_title = ? AND skill = ?
    """, (job_title, skill))

    existing = cursor.fetchone()

    if existing:
        cursor.execute("""
            UPDATE learning_progress
            SET completed = ?
            WHERE job_title = ? AND skill = ?
        """, (int(completed), job_title, skill))
    else:
        cursor.execute("""
            INSERT INTO learning_progress
            (job_title, skill, completed)
            VALUES (?, ?, ?)
        """, (job_title, skill, int(completed)))

    conn.commit()
    conn.close()

def get_learning_progress(job_title):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT skill, completed
        FROM learning_progress
        WHERE job_title = ?
    """, (job_title,))

    rows = cursor.fetchall()
    conn.close()

    return {skill: bool(completed) for skill, completed in rows}

