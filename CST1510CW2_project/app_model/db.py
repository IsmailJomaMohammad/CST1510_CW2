import sqlite3
from pathlib import Path

DB_PATH = Path("DATA") / "students.db"


def connect_database():
    DB_PATH.parent.mkdir(exist_ok=True)
    return sqlite3.connect(DB_PATH)