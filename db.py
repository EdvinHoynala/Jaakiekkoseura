"""Database connection and query execution helpers."""

import sqlite3
from flask import g


def get_connection():
    """Open a SQLite database connection with foreign keys enabled."""
    con = sqlite3.connect("database.db")
    con.execute("PRAGMA foreign_keys = ON")
    con.row_factory = sqlite3.Row
    return con


def execute(sql, params=None):
    """Execute a modifying SQL statement and save the last inserted row ID."""
    if params is None:
        params = []
    con = get_connection()
    result = con.execute(sql, params)
    con.commit()
    g.last_insert_id = result.lastrowid
    con.close()


def last_insert_id():
    """Return the ID of the last inserted database row."""
    return g.last_insert_id


def query(sql, params=None):
    """Execute a SELECT SQL query and return all resulting rows."""
    if params is None:
        params = []
    con = get_connection()
    result = con.execute(sql, params).fetchall()
    con.close()
    return result
