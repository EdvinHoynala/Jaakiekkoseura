"""Database operations for user accounts and authentication."""

import sqlite3
from werkzeug.security import check_password_hash, generate_password_hash
import db


def create_user(username, password):
    """Create a new user account. Raise IntegrityError if username is taken."""
    password_hash = generate_password_hash(password)
    sql = "INSERT INTO users (username, password_hash) VALUES (?, ?)"
    try:
        db.execute(sql, [username, password_hash])
    except sqlite3.IntegrityError as exc:
        raise sqlite3.IntegrityError("Käyttäjätunnus on varattu!") from exc


def user_exists(username):
    """Return True if a user with the given username already exists."""
    sql = "SELECT id FROM users WHERE username = ?"
    result = db.query(sql, [username])
    return len(result) > 0


def check_login(username, password):
    """Verify username and password and return user ID if valid, else None."""
    sql = "SELECT id, password_hash FROM users WHERE username = ?"
    result = db.query(sql, [username])
    if not result:
        return None

    user_id = result[0]["id"]
    password_hash = result[0]["password_hash"]
    if check_password_hash(password_hash, password):
        return user_id
    return None


def get_user(user_id):
    """Return user ID and username by user ID, or None if not found."""
    sql = "SELECT id, username FROM users WHERE id = ?"
    result = db.query(sql, [user_id])
    return result[0] if result else None


def get_announcements(user_id):
    """Return all announcements created by the specified user."""
    sql = "SELECT id, title FROM announcements WHERE user_id = ? ORDER BY id DESC"
    return db.query(sql, [user_id])
