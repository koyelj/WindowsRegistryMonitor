
import sqlite3
import json
from pathlib import Path
from datetime import datetime


DATABASE_FILE = Path("database/registry_monitor.db")


def get_connection():
    DATABASE_FILE.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE_FILE)
    connection.row_factory = sqlite3.Row

    return connection


def initialize_database():
    """Create database tables."""

    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS registry_changes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                registry_key TEXT NOT NULL,
                value_name TEXT NOT NULL,
                change_type TEXT NOT NULL,
                old_value TEXT,
                new_value TEXT,
                timestamp TEXT NOT NULL
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                severity TEXT NOT NULL,
                message TEXT NOT NULL,
                registry_key TEXT,
                value_name TEXT,
                timestamp TEXT NOT NULL
            )
        """)


def save_registry_changes(changes):
    """Save detected registry changes."""

    if not changes:
        return

    with get_connection() as connection:
        for change in changes:
            connection.execute("""
                INSERT INTO registry_changes (
                    registry_key,
                    value_name,
                    change_type,
                    old_value,
                    new_value,
                    timestamp
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                change.get("registry_key", ""),
                change.get("value_name", ""),
                change.get("change_type", "UNKNOWN"),
                json.dumps(change.get("old_value")),
                json.dumps(change.get("new_value")),
                datetime.now().isoformat()
            ))


def save_alerts(alert_list):
    """Save generated security alerts."""

    if not alert_list:
        return

    with get_connection() as connection:
        for alert in alert_list:
            connection.execute("""
                INSERT INTO alerts (
                    severity,
                    message,
                    registry_key,
                    value_name,
                    timestamp
                )
                VALUES (?, ?, ?, ?, ?)
            """, (
                alert.get("severity", "LOW"),
                alert.get("message", ""),
                alert.get("registry_key", ""),
                alert.get("value_name", ""),
                alert.get("timestamp", datetime.now().isoformat())
            ))


def get_recent_changes(limit=50):
    with get_connection() as connection:
        rows = connection.execute("""
            SELECT * FROM registry_changes
            ORDER BY id DESC LIMIT ?
        """, (limit,)).fetchall()

    return [dict(row) for row in rows]


def get_recent_alerts(limit=50):
    with get_connection() as connection:
        rows = connection.execute("""
            SELECT * FROM alerts
            ORDER BY id DESC LIMIT ?
        """, (limit,)).fetchall()

    return [dict(row) for row in rows]
