"""Database helper functions for SQLite connection management."""

import sqlite3
from flask import g


def get_connection():
    """Open a SQLite connection with row factory and timeout enabled."""
    con = sqlite3.connect("database.db", timeout=10)
    con.execute("PRAGMA foreign_keys = ON")
    con.row_factory = sqlite3.Row
    return con


def execute(sql, params=None):
    """Execute a write query (INSERT, UPDATE, DELETE) and close the connection."""
    if params is None:
        params = []
    con = get_connection()
    try:
        result = con.execute(sql, params)
        con.commit()
        g.last_insert_id = result.lastrowid
    finally:
        con.close()


def last_insert_id():
    """Return the last inserted row ID from the current request context."""
    return g.last_insert_id


def query(sql, params=None):
    """Execute a SELECT query and return all fetched rows."""
    if params is None:
        params = []
    con = get_connection()
    try:
        result = con.execute(sql, params).fetchall()
    finally:
        con.close()
    return result
