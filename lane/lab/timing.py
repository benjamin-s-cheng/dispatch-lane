"""Timing numbers for the desk. Minutes, not a metrics product."""


def minutes_between(start, end):
    return max(0.0, (float(end) - float(start)) / 60.0)


def percentile(values, pct):
    if not values:
        return 0.0
    ordered = sorted(values)
    if pct <= 0:
        return ordered[0]
    if pct >= 100:
        return ordered[-1]
    rank = (pct / 100.0) * (len(ordered) - 1)
    low = int(rank)
    high = min(low + 1, len(ordered) - 1)
    weight = rank - low
    return ordered[low] * (1 - weight) + ordered[high] * weight


def mean(values):
    if not values:
        return 0.0
    return sum(values) / float(len(values))


def summarize(samples):
    return {
        "count": len(samples),
        "mean": round(mean(samples), 2),
        "p50": round(percentile(samples, 50), 2),
        "p90": round(percentile(samples, 90), 2),
        "max": round(max(samples), 2) if samples else 0,
    }


def from_tickets(tickets):
    samples = []
    for ticket in tickets:
        if ticket.get("status") != "closed":
            continue
        opened = ticket.get("opened_at")
        updated = ticket.get("updated_at")
        if opened is None or updated is None:
            continue
        samples.append(minutes_between(opened, updated))
    return summarize(samples)


def by_intent(tickets):
    groups = {}
    for ticket in tickets:
        groups.setdefault(ticket.get("intent") or "other", []).append(ticket)
    return {intent: from_tickets(rows) for intent, rows in groups.items()}


def slower_than(tickets, minutes):
    slow = []
    for ticket in tickets:
        if ticket.get("status") != "closed":
            continue
        elapsed = minutes_between(ticket.get("opened_at") or 0, ticket.get("updated_at") or 0)
        if elapsed >= minutes:
            slow.append({"id": ticket.get("id"), "minutes": round(elapsed, 2), "intent": ticket.get("intent")})
    slow.sort(key=lambda row: row["minutes"], reverse=True)
    return slow


def open_ages(tickets, now):
    ages = []
    for ticket in tickets:
        if ticket.get("status") == "closed":
            continue
        ages.append(minutes_between(ticket.get("opened_at") or now, now))
    return summarize(ages)
