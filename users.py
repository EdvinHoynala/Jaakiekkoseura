"""Database operations for user accounts and authentication."""

import sqlite3
from werkzeug.security import check_password_hash, generate_password_hash
import db


def get_user(user_id):
    """Return user ID and username by user ID, or None if not found."""
    sql = "SELECT id, username FROM users WHERE id = ?"
    result = db.query(sql, [user_id])
    return result[0] if result else None


def create_user(username, password):
    """Create a new user account and return True, or False if username is taken."""
    password_hash = generate_password_hash(password)
    sql = "INSERT INTO users (username, password_hash) VALUES (?, ?)"
    try:
        db.execute(sql, [username, password_hash])
        return True
    except sqlite3.IntegrityError:
        return False


def check_login(username, password):
    """Verify login credentials and return user ID if valid, else None."""
    sql = "SELECT id, password_hash FROM users WHERE username = ?"
    result = db.query(sql, [username])
    if not result:
        return None

    user_id = result[0]["id"]
    password_hash = result[0]["password_hash"]
    if check_password_hash(password_hash, password):
        return user_id
    return None
