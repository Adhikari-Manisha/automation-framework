import sqlite3
import os
from core.config import SQLITE_DB_PATH
from core.logger import get_logger

logger = get_logger("DBClient")

os.makedirs(os.path.dirname(SQLITE_DB_PATH), exist_ok=True)


def get_conn():
    conn = sqlite3.connect(SQLITE_DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_schema():
    conn = get_conn()

    base_dir = os.path.dirname(os.path.abspath(__file__))
    schema_path = os.path.join(base_dir, "schema.sql")

    if not os.path.exists(schema_path):
        raise FileNotFoundError(f"Schema file not found: {schema_path}")

    with open(schema_path, "r") as f:
        conn.executescript(f.read())

    conn.commit()
    conn.close()
    logger.info("Database schema initialized.")


def insert_user(id: int, name: str, status: str):
    conn = get_conn()
    conn.execute(
        "INSERT INTO users (id, name, status) VALUES (?, ?, ?)",
        (id, name, status),
    )
    conn.commit()
    conn.close()


def get_active_count():
    conn = get_conn()
    cur = conn.execute("SELECT COUNT(*) FROM users WHERE status='active'")
    count = cur.fetchone()[0]
    conn.close()
    return count


def get_user_names_sorted():
    conn = get_conn()
    cur = conn.execute("SELECT name FROM users ORDER BY name ASC")
    names = [r[0] for r in cur.fetchall()]
    conn.close()
    return names

def get_ids():
    conn = get_conn()
    cur = conn.execute("SELECT id FROM users")
    ids = [r[0] for r in cur.fetchall()]
    conn.close()
    return ids
