import os
import sqlite3
import threading
import time
import uuid


class JobQueue:
    def __init__(self, path):
        folder = os.path.dirname(path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        self.path = path
        self._lock = threading.Lock()
        self.conn = sqlite3.connect(path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("PRAGMA journal_mode=WAL")
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS jobs (
                id TEXT PRIMARY KEY,
                intent TEXT NOT NULL,
                text TEXT NOT NULL,
                status TEXT NOT NULL,
                created_at REAL NOT NULL
            )
            """
        )
        self.conn.commit()

    def enqueue(self, intent, text):
        job_id = uuid.uuid4().hex[:12]
        with self._lock:
            with self.conn:
                self.conn.execute(
                    "INSERT INTO jobs (id, intent, text, status, created_at) VALUES (?, ?, ?, ?, ?)",
                    (job_id, intent, text, "queued", time.time()),
                )
        return job_id

    def pending(self, limit=20):
        with self._lock:
            rows = self.conn.execute(
                "SELECT id, intent, text, status, created_at FROM jobs WHERE status = ? ORDER BY created_at LIMIT ?",
                ("queued", limit),
            ).fetchall()
        return [dict(row) for row in rows]

    def list_all(self):
        with self._lock:
            rows = self.conn.execute(
                "SELECT id, intent, text, status, created_at FROM jobs ORDER BY created_at"
            ).fetchall()
        return [dict(row) for row in rows]

    def mark(self, job_id, status):
        with self._lock:
            with self.conn:
                self.conn.execute("UPDATE jobs SET status = ? WHERE id = ?", (status, job_id))

    def close(self):
        self.conn.close()


def work_once(queue, log_path):
    """Claim one queued job and append a line. Returns the job id or None."""
    pending = queue.pending(limit=1)
    if not pending:
        return None
    job = pending[0]
    folder = os.path.dirname(log_path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(log_path, "a", encoding="utf-8") as handle:
        handle.write("%s %s %s\n" % (job["id"], job["intent"], job["text"].replace("\n", " ")))
    queue.mark(job["id"], "noted")
    return job["id"]
