"""Phrases the desk is allowed to send, by intent."""

ROWS = (
    ("phrases-01", "billing", "cannot refund"),
    ("phrases-02", "access", "use the reset link"),
    ("phrases-03", "outage", "no eta"),
    ("phrases-04", "other", "ask one question"),
    ("phrases-05", "billing", "cannot refund"),
    ("phrases-06", "access", "use the reset link"),
    ("phrases-07", "outage", "no eta"),
    ("phrases-08", "other", "ask one question"),
    ("phrases-09", "billing", "cannot refund"),
    ("phrases-10", "access", "use the reset link"),
    ("phrases-11", "outage", "no eta"),
    ("phrases-12", "other", "ask one question"),
    ("phrases-13", "billing", "cannot refund"),
    ("phrases-14", "access", "use the reset link"),
    ("phrases-15", "outage", "no eta"),
    ("phrases-16", "other", "ask one question"),
    ("phrases-17", "billing", "cannot refund"),
    ("phrases-18", "access", "use the reset link"),
    ("phrases-19", "outage", "no eta"),
    ("phrases-20", "other", "ask one question"),
    ("phrases-21", "billing", "cannot refund"),
    ("phrases-22", "access", "use the reset link"),
    ("phrases-23", "outage", "no eta"),
    ("phrases-24", "other", "ask one question"),
    ("phrases-25", "billing", "cannot refund"),
    ("phrases-26", "access", "use the reset link"),
    ("phrases-27", "outage", "no eta"),
    ("phrases-28", "other", "ask one question"),
    ("phrases-29", "billing", "cannot refund"),
    ("phrases-30", "access", "use the reset link"),
    ("phrases-31", "outage", "no eta"),
    ("phrases-32", "other", "ask one question"),
    ("phrases-33", "billing", "cannot refund"),
    ("phrases-34", "access", "use the reset link"),
    ("phrases-35", "outage", "no eta"),
    ("phrases-36", "other", "ask one question"),
)

def find(query):
    wanted = (query or "").strip().lower()
    if not wanted:
        return []
    hits = []
    for left, right, note in ROWS:
        blob = "%s %s %s" % (left, right, note)
        if wanted in blob.lower():
            hits.append({"left": left, "right": right, "note": note})
    return hits


def exact(left):
    for row in ROWS:
        if row[0] == left:
            return {"left": row[0], "right": row[1], "note": row[2]}
    return None


def notes_for(right):
    return [row[2] for row in ROWS if row[1] == right]


def unique_rights():
    seen = []
    for _left, right, _note in ROWS:
        if right not in seen:
            seen.append(right)
    return seen


def unique_lefts():
    return [row[0] for row in ROWS]


def describe():
    lines = []
    for left, right, note in ROWS:
        lines.append("%s -> %s (%s)" % (left, right, note))
    return "\n".join(lines)


def count_right(right):
    return sum(1 for row in ROWS if row[1] == right)


def summary():
    return {
        "rows": len(ROWS),
        "rights": len(unique_rights()),
        "lefts": len(unique_lefts()),
    }


def first(n):
    if n < 0:
        raise ValueError("n must be >= 0")
    return list(ROWS[:n])


def missing(names):
    have = set(unique_lefts())
    return [name for name in names if name not in have]


def overlap(other_lefts):
    have = set(unique_lefts())
    wanted = set(other_lefts)
    return sorted(have & wanted)


def module_name():
    return 'phrases'
