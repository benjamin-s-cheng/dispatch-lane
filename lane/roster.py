"""Who is on the desk, and which open tickets sit in which queue."""

from lane.deskbook import queue_name
from lane.tickets import sla_state

SHIFTS = {
    0: "desk-a",
    1: "desk-b",
    2: "desk-a",
    3: "desk-c",
    4: "desk-b",
    5: "desk-c",
    6: "desk-a",
}


def on_call(weekday):
    if weekday not in SHIFTS:
        raise ValueError("weekday must be 0..6")
    return SHIFTS[weekday]


def assign(ticket, weekday):
    updated = dict(ticket)
    updated["owner"] = on_call(weekday)
    updated["queue"] = queue_name(ticket.get("intent") or "other")
    return updated


def board(tickets, now):
    columns = {}
    for ticket in tickets:
        if ticket.get("status") == "closed":
            continue
        name = queue_name(ticket.get("intent") or "other")
        column = columns.setdefault(name, {"queue": name, "tickets": [], "breached": 0})
        row = {
            "id": ticket.get("id"),
            "intent": ticket.get("intent"),
            "status": ticket.get("status"),
            "sla": sla_state(ticket, now),
            "owner": ticket.get("owner"),
        }
        column["tickets"].append(row)
        if row["sla"] == "breached":
            column["breached"] += 1
    return [columns[key] for key in sorted(columns)]


def find_tickets(tickets, query):
    needle = (query or "").lower().strip()
    if not needle:
        return []
    hits = []
    for ticket in tickets:
        hay = "%s %s" % (ticket.get("text") or "", ticket.get("reply") or "")
        if needle in hay.lower():
            hits.append(ticket)
    return hits
