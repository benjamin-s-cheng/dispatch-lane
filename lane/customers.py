"""People who write in, separate from the ticket row."""

import os
import re
import sqlite3
import threading
import time

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


class CustomerBook:
    def __init__(self, path):
        folder = os.path.dirname(path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        self._lock = threading.Lock()
        self.conn = sqlite3.connect(path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS customers (
                email TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                notes TEXT NOT NULL,
                updated_at REAL NOT NULL
            )
            """
        )
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS customer_tickets (
                email TEXT NOT NULL,
                ticket_id TEXT NOT NULL,
                UNIQUE(email, ticket_id)
            )
            """
        )
        self.conn.commit()

    def upsert(self, email, name, notes="", updated_at=None):
        now = time.time() if updated_at is None else updated_at
        with self._lock:
            with self.conn:
                self.conn.execute(
                    """
                    INSERT INTO customers (email, name, notes, updated_at) VALUES (?, ?, ?, ?)
                    ON CONFLICT(email) DO UPDATE SET
                        name = excluded.name,
                        notes = excluded.notes,
                        updated_at = excluded.updated_at
                    """,
                    (email.lower(), name, notes or "", now),
                )

    def link(self, email, ticket_id):
        with self._lock:
            with self.conn:
                self.conn.execute(
                    "INSERT OR IGNORE INTO customer_tickets (email, ticket_id) VALUES (?, ?)",
                    (email.lower(), ticket_id),
                )

    def for_email(self, email):
        with self._lock:
            row = self.conn.execute("SELECT email, name, notes, updated_at FROM customers WHERE email = ?", (email.lower(),)).fetchone()
            links = self.conn.execute(
                "SELECT ticket_id FROM customer_tickets WHERE email = ? ORDER BY ticket_id",
                (email.lower(),),
            ).fetchall()
        if row is None:
            return None
        found = dict(row)
        found["tickets"] = [item["ticket_id"] for item in links]
        return found

    def close(self):
        self.conn.close()


def email_in(text):
    found = EMAIL.findall(text or "")
    return found[0].lower() if found else None


def attach_customer(book, ticket, text, name):
    email = email_in(text)
    if not email:
        return None
    book.upsert(email, name)
    book.link(email, ticket["id"])
    return email
