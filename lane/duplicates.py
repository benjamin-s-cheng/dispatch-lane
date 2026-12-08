"""Group tickets that mention the same invoice. The keeper is the oldest."""

import re

INVOICE = re.compile(r"\bINV-\d+\b", re.I)


def invoice_key(text):
    found = INVOICE.findall(text or "")
    if not found:
        return None
    return found[0].upper()


def groups(tickets):
    buckets = {}
    for ticket in tickets:
        key = invoice_key(ticket.get("text") or "")
        if not key:
            continue
        buckets.setdefault(key, []).append(ticket)
    rows = []
    for key, members in buckets.items():
        if len(members) < 2:
            continue
        ordered = sorted(members, key=lambda item: item.get("opened_at") or 0)
        rows.append(
            {
                "invoice": key,
                "keep": ordered[0]["id"],
                "merge": [item["id"] for item in ordered[1:]],
                "count": len(ordered),
            }
        )
    rows.sort(key=lambda row: row["invoice"])
    return rows


def should_escalate(ticket, now):
    """Outage past an hour, or anything already marked breached by the caller via sla."""
    from lane.tickets import sla_state

    if ticket.get("status") in ("escalated", "closed"):
        return False
    if ticket.get("intent") == "outage" and sla_state(ticket, now) == "breached":
        return True
    if sla_state(ticket, now) == "breached" and ticket.get("intent") == "access":
        return True
    return False
