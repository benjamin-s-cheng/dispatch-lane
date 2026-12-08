"""How old an open ticket is, in buckets I can scan in the morning."""

BUCKETS = (
    ("fresh", 0, 2),
    ("day", 2, 24),
    ("stale", 24, 72),
    ("old", 72, 24 * 14),
    ("ancient", 24 * 14, 10 ** 9),
)


def age_hours(opened_at, now):
    return max(0.0, (now - float(opened_at)) / 3600.0)


def bucket_for(hours):
    for name, start, end in BUCKETS:
        if start <= hours < end:
            return name
    return "ancient"


def label(ticket, now):
    if ticket.get("status") == "closed":
        return "closed"
    return bucket_for(age_hours(ticket.get("opened_at") or now, now))


def group(tickets, now):
    columns = {name: [] for name, _start, _end in BUCKETS}
    columns["closed"] = []
    for ticket in tickets:
        columns.setdefault(label(ticket, now), []).append(ticket)
    return columns


def counts(tickets, now):
    grouped = group(tickets, now)
    return {name: len(rows) for name, rows in grouped.items()}


def oldest_open(tickets, now):
    open_rows = [ticket for ticket in tickets if ticket.get("status") != "closed"]
    if not open_rows:
        return None
    open_rows.sort(key=lambda ticket: ticket.get("opened_at") or now)
    ticket = open_rows[0]
    return {"id": ticket.get("id"), "hours": round(age_hours(ticket.get("opened_at") or now, now), 2), "bucket": label(ticket, now)}


def older_than(tickets, now, hours):
    found = []
    for ticket in tickets:
        if ticket.get("status") == "closed":
            continue
        age = age_hours(ticket.get("opened_at") or now, now)
        if age >= hours:
            found.append({"id": ticket.get("id"), "hours": round(age, 2)})
    found.sort(key=lambda row: row["hours"], reverse=True)
    return found


def summary_line(tickets, now):
    tallies = counts(tickets, now)
    parts = ["%s %d" % (name, tallies.get(name, 0)) for name, _s, _e in BUCKETS]
    parts.append("closed %d" % tallies.get("closed", 0))
    return ", ".join(parts)


def needs_a_look(tickets, now):
    """Stale or worse, still open. Fresh tickets can wait."""
    return [ticket for ticket in tickets if label(ticket, now) in ("stale", "old", "ancient")]
