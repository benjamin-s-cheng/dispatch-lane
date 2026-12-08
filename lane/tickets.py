"""Tickets, the state machine, and the SLA clock.

The chat draft is not the record. The ticket is. A reply can be wrong
and rewritten. The status only moves along TRANSITIONS.
"""

import os
import sqlite3
import threading
import time
import uuid

STATES = ("new", "triaged", "drafted", "waiting", "escalated", "closed")
TRANSITIONS = {
    "new": {"triaged", "closed"},
    "triaged": {"drafted", "escalated", "closed"},
    "drafted": {"waiting", "escalated", "closed"},
    "waiting": {"drafted", "escalated", "closed"},
    "escalated": {"drafted", "closed"},
    "closed": set(),
}
SLA_HOURS = {"billing": 48, "access": 4, "outage": 1, "other": 72}


class TicketError(ValueError):
    pass


def can_move(status, target):
    return target in TRANSITIONS.get(status, set())


def apply_move(ticket, target, note="", now=None):
    if not can_move(ticket["status"], target):
        raise TicketError("cannot move %s -> %s" % (ticket["status"], target))
    now = time.time() if now is None else now
    updated = dict(ticket)
    history = list(ticket.get("history") or [])
    history.append({"from": ticket["status"], "to": target, "note": note, "at": now})
    updated["status"] = target
    updated["history"] = history
    updated["updated_at"] = now
    return updated


def sla_state(ticket, now):
    if ticket["status"] == "closed":
        return "closed"
    hours = SLA_HOURS.get(ticket.get("intent") or "other", 72)
    limit = hours * 3600.0
    age = now - float(ticket["opened_at"])
    if age > limit:
        return "breached"
    if age >= limit * 0.75:
        return "due"
    return "ok"


def breach_list(tickets, now):
    return [ticket for ticket in tickets if sla_state(ticket, now) == "breached"]


class TicketBook:
    def __init__(self, path):
        folder = os.path.dirname(path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        self._lock = threading.Lock()
        self.conn = sqlite3.connect(path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("PRAGMA journal_mode=WAL")
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS tickets (
                id TEXT PRIMARY KEY,
                intent TEXT NOT NULL,
                status TEXT NOT NULL,
                text TEXT NOT NULL,
                reply TEXT NOT NULL,
                opened_at REAL NOT NULL,
                updated_at REAL NOT NULL,
                history TEXT NOT NULL
            )
            """
        )
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS audit (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ticket_id TEXT NOT NULL,
                action TEXT NOT NULL,
                detail TEXT NOT NULL,
                created_at REAL NOT NULL
            )
            """
        )
        self.conn.commit()

    def create(self, intent, text, reply="", opened_at=None):
        import json

        now = time.time() if opened_at is None else opened_at
        ticket = {
            "id": "T-" + uuid.uuid4().hex[:8],
            "intent": intent,
            "status": "new",
            "text": text,
            "reply": reply or "",
            "opened_at": now,
            "updated_at": now,
            "history": [],
        }
        self._insert(ticket)
        self.audit(ticket["id"], "open", intent)
        return ticket

    def _insert(self, ticket):
        import json

        with self._lock:
            with self.conn:
                self.conn.execute(
                    """
                    INSERT INTO tickets (id, intent, status, text, reply, opened_at, updated_at, history)
                    VALUES (:id, :intent, :status, :text, :reply, :opened_at, :updated_at, :history)
                    """,
                    {
                        "id": ticket["id"],
                        "intent": ticket["intent"],
                        "status": ticket["status"],
                        "text": ticket["text"],
                        "reply": ticket["reply"],
                        "opened_at": ticket["opened_at"],
                        "updated_at": ticket["updated_at"],
                        "history": json.dumps(ticket.get("history") or []),
                    },
                )

    def _row(self, row):
        import json

        ticket = dict(row)
        ticket["history"] = json.loads(ticket["history"] or "[]")
        return ticket

    def get(self, ticket_id):
        with self._lock:
            row = self.conn.execute("SELECT * FROM tickets WHERE id = ?", (ticket_id,)).fetchone()
        return self._row(row) if row else None

    def save(self, ticket):
        import json

        with self._lock:
            with self.conn:
                self.conn.execute(
                    """
                    UPDATE tickets
                    SET status = ?, reply = ?, updated_at = ?, history = ?
                    WHERE id = ?
                    """,
                    (
                        ticket["status"],
                        ticket.get("reply") or "",
                        ticket["updated_at"],
                        json.dumps(ticket.get("history") or []),
                        ticket["id"],
                    ),
                )

    def move(self, ticket_id, target, note="", now=None):
        ticket = self.get(ticket_id)
        if ticket is None:
            raise TicketError("missing ticket %s" % ticket_id)
        updated = apply_move(ticket, target, note=note, now=now)
        self.save(updated)
        self.audit(ticket_id, "move", "%s->%s" % (ticket["status"], target))
        return updated

    def list_all(self):
        with self._lock:
            rows = self.conn.execute("SELECT * FROM tickets ORDER BY opened_at").fetchall()
        return [self._row(row) for row in rows]

    def audit(self, ticket_id, action, detail):
        with self._lock:
            with self.conn:
                self.conn.execute(
                    "INSERT INTO audit (ticket_id, action, detail, created_at) VALUES (?, ?, ?, ?)",
                    (ticket_id, action, detail, time.time()),
                )

    def audit_log(self, ticket_id=None):
        with self._lock:
            if ticket_id:
                rows = self.conn.execute(
                    "SELECT ticket_id, action, detail, created_at FROM audit WHERE ticket_id = ? ORDER BY id",
                    (ticket_id,),
                ).fetchall()
            else:
                rows = self.conn.execute(
                    "SELECT ticket_id, action, detail, created_at FROM audit ORDER BY id"
                ).fetchall()
        return [dict(row) for row in rows]

    def close(self):
        self.conn.close()


def tally(tickets):
    by_status = {state: 0 for state in STATES}
    by_intent = {}
    for ticket in tickets:
        by_status[ticket["status"]] = by_status.get(ticket["status"], 0) + 1
        by_intent[ticket["intent"]] = by_intent.get(ticket["intent"], 0) + 1
    open_count = sum(count for state, count in by_status.items() if state != "closed")
    return {"open": open_count, "by_status": by_status, "by_intent": by_intent}
