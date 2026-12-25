"""
tests/test_portal.py - Tests for users.py and records.py.

Run them:  python -m pytest
"""

import sqlite3

import pytest

from app_model.records import (
    add_record,
    count_records,
    delete_record,
    get_columns,
    search_records,
    update_record,
)
from app_model.schema import create_user_table
from app_model.users import (
    check_password,
    hash_password,
    login_user,
    register_user,
)


@pytest.fixture
def conn():
    """Make a fresh empty database in memory for each test."""
    connection = sqlite3.connect(":memory:")
    create_user_table(connection)
    connection.execute(
        """
        CREATE TABLE records (
            row_id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER,
            name TEXT,
            subject TEXT,
            mark INTEGER
        )
        """
    )
    connection.commit()
    yield connection
    connection.close()


def make_row(name="Test Student", mark=50):
    """A sample row to add to the records table."""
    return {"student_id": 999, "name": name, "subject": "Maths", "mark": mark}


# ---- users: hashing, register, login ----

def test_hash_is_not_the_password():
    """The stored hash must never equal the real password."""
    assert hash_password("password123") != "password123"


def test_same_password_gives_different_hashes():
    """The salt makes two hashes of the same password different."""
    assert hash_password("password123") != hash_password("password123")


def test_check_password_right_and_wrong():
    """checkpw accepts the right password and rejects a wrong one."""
    stored = hash_password("password123")
    assert check_password("password123", stored) is True
    assert check_password("wrongpassword", stored) is False


def test_register_rejects_short_password(conn):
    """A password under 8 characters must fail."""
    ok, message = register_user(conn, "sam", "short")
    assert ok is False


def test_register_rejects_duplicate_username(conn):
    """The same username cannot be registered twice."""
    register_user(conn, "sam", "password123")
    ok, message = register_user(conn, "sam", "password123")
    assert ok is False


def test_login_works_then_fails_with_wrong_password(conn):
    """Right password logs in, wrong password does not."""
    register_user(conn, "sam", "password123")
    assert login_user(conn, "sam", "password123")[0] is True
    assert login_user(conn, "sam", "wrongpassword")[0] is False


# ---- records: add, search, update, delete ----

def test_add_record_increases_count(conn):
    """Adding one row makes the count go up by one."""
    add_record(conn, make_row())
    assert count_records(conn) == 1


def test_update_record_changes_value(conn):
    """Update changes the mark and reports success."""
    add_record(conn, make_row())
    assert update_record(conn, 1, "mark", 90) is True
    found = search_records(conn, "name", "Test")
    assert found.iloc[0]["mark"] == 90


def test_delete_record_removes_row_and_missing_id_fails(conn):
    """Delete removes the row, and a row that does not exist returns False."""
    add_record(conn, make_row())
    assert delete_record(conn, 1) is True
    assert count_records(conn) == 0
    assert delete_record(conn, 1) is False


