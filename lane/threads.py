"""A thread of messages hung off a ticket. The ticket status is separate."""

import os
import sqlite3
import threading
import time
import uuid


class ThreadBook:
    def __init__(self, path):
        folder = os.path.dirname(path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        self._lock = threading.Lock()
        self.conn = sqlite3.connect(path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS threads (
                id TEXT PRIMARY KEY,
                ticket_id TEXT NOT NULL,
                title TEXT NOT NULL,
                created_at REAL NOT NULL
            )
            """
        )
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                thread_id TEXT NOT NULL,
                author TEXT NOT NULL,
                body TEXT NOT NULL,
                created_at REAL NOT NULL
            )
            """
        )
        self.conn.commit()

    def open(self, ticket_id, title, created_at=None):
        thread_id = "TH-" + uuid.uuid4().hex[:8]
        now = time.time() if created_at is None else created_at
        with self._lock:
            with self.conn:
                self.conn.execute(
                    "INSERT INTO threads (id, ticket_id, title, created_at) VALUES (?, ?, ?, ?)",
                    (thread_id, ticket_id, title, now),
                )
        return thread_id

    def post(self, thread_id, author, body, created_at=None):
        now = time.time() if created_at is None else created_at
        with self._lock:
            with self.conn:
                self.conn.execute(
                    "INSERT INTO messages (thread_id, author, body, created_at) VALUES (?, ?, ?, ?)",
                    (thread_id, author, body, now),
                )

    def transcript(self, thread_id):
        with self._lock:
            rows = self.conn.execute(
                """
                SELECT author, body, created_at FROM messages
                WHERE thread_id = ? ORDER BY id
                """,
                (thread_id,),
            ).fetchall()
        return [dict(row) for row in rows]

    def for_ticket(self, ticket_id):
        with self._lock:
            rows = self.conn.execute(
                "SELECT id, ticket_id, title, created_at FROM threads WHERE ticket_id = ? ORDER BY created_at",
                (ticket_id,),
            ).fetchall()
        return [dict(row) for row in rows]

    def close(self):
        self.conn.close()


def weekly(tickets, start, end):
    opened = [ticket for ticket in tickets if start <= ticket["opened_at"] < end]
    closed = [ticket for ticket in tickets if ticket["status"] == "closed" and start <= ticket["updated_at"] < end]
    by_intent = {}
    for ticket in opened:
        by_intent[ticket["intent"]] = by_intent.get(ticket["intent"], 0) + 1
    lines = [
        "# week",
        "",
        "opened %d, closed %d" % (len(opened), len(closed)),
        "",
    ]
    for intent in sorted(by_intent):
        lines.append("- %s: %d" % (intent, by_intent[intent]))
    if not by_intent:
        lines.append("- nothing opened")
    return "\n".join(lines) + "\n"
