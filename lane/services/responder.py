from lane.config import db_path, port
from lane.httputil import serve
from lane.jobs import JobQueue
from lane.respond import Responder

QUEUE = JobQueue(db_path())
RESPONDER = Responder()


def main():
    def health(_payload):
        return {"ok": True}

    def draft(payload):
        decision = payload.get("decision") or {}
        text = payload.get("text", "")
        drafted = RESPONDER.draft(text, decision)
        if decision.get("queue"):
            drafted["job_id"] = QUEUE.enqueue(decision.get("intent", "outage"), text)
        else:
            drafted["job_id"] = None
        return drafted

    serve({("GET", "/health"): health, ("POST", "/draft"): draft}, port(8203))


if __name__ == "__main__":
    main()
