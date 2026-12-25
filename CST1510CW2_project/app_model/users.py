"""
users.py - Register and log in users. Passwords are hashed with bcrypt.
"""

import sqlite3

import bcrypt


class User:
    """One user of the app. Holds the id, username, password hash and role."""

    def __init__(self, user_id, username, password_hash, role="student"):
        self.user_id = user_id
        self.username = username
        self.password_hash = password_hash
        self.role = role

    @classmethod
    def from_row(cls, row):
        """Build a User from a database row, or return None if there is no row."""
        if row is None:
            return None
        return cls(row[0], row[1], row[2], row[3])

    def check_password(self, password):
        """Return True if the password matches this user's stored hash."""
        return bcrypt.checkpw(password.encode(), self.password_hash.encode())

    def is_admin(self):
        """Return True if this user is an admin."""
        return self.role == "admin"


def hash_password(password):
    """Turn a password into a salted bcrypt hash, so we never store the real one."""
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode(), salt).decode()


def check_password(password, stored_hash):
    """Return True if the password matches the stored bcrypt hash."""
    return bcrypt.checkpw(password.encode(), stored_hash.encode())


def get_user(conn, username):
    """Find one user by username. Returns the row, or None if not found."""
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, username, password_hash, role FROM users WHERE username = ?",
        (username,),
    )
    return cursor.fetchone()


def register_user(conn, username, password):
    """Add a new user. Returns (True or False, message)."""
    username = username.strip()

    if not username:
        return False, "Please enter a username."
    if len(password) < 8:
        return False, "Password must be at least 8 characters."
    if get_user(conn, username):
        return False, "That username is already taken."

    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            (username, hash_password(password)),
        )
        conn.commit()
        return True, "Registered! You can log in now."
    except sqlite3.Error as error:
        return False, f"Could not register: {error}"


def login_user(conn, username, password):
    """Check a username and password. Returns (True or False, message)."""
    user = User.from_row(get_user(conn, username.strip()))

    if user is None:
        return False, "Invalid username or password."
    if not user.check_password(password):
        return False, "Invalid username or password."

    return True, "Logged in."