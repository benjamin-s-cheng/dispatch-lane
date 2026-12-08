"""Named backlog items and the queue they belong on."""

ROWS = (
    ("backlog-01", "money", "duplicate charge"),
    ("backlog-02", "accounts", "locked login"),
    ("backlog-03", "incident", "api down"),
    ("backlog-04", "triage", "unclear ask"),
    ("backlog-05", "money", "duplicate charge"),
    ("backlog-06", "accounts", "locked login"),
    ("backlog-07", "incident", "api down"),
    ("backlog-08", "triage", "unclear ask"),
    ("backlog-09", "money", "duplicate charge"),
    ("backlog-10", "accounts", "locked login"),
    ("backlog-11", "incident", "api down"),
    ("backlog-12", "triage", "unclear ask"),
    ("backlog-13", "money", "duplicate charge"),
    ("backlog-14", "accounts", "locked login"),
    ("backlog-15", "incident", "api down"),
    ("backlog-16", "triage", "unclear ask"),
    ("backlog-17", "money", "duplicate charge"),
    ("backlog-18", "accounts", "locked login"),
    ("backlog-19", "incident", "api down"),
    ("backlog-20", "triage", "unclear ask"),
    ("backlog-21", "money", "duplicate charge"),
    ("backlog-22", "accounts", "locked login"),
    ("backlog-23", "incident", "api down"),
    ("backlog-24", "triage", "unclear ask"),
    ("backlog-25", "money", "duplicate charge"),
    ("backlog-26", "accounts", "locked login"),
    ("backlog-27", "incident", "api down"),
    ("backlog-28", "triage", "unclear ask"),
    ("backlog-29", "money", "duplicate charge"),
    ("backlog-30", "accounts", "locked login"),
    ("backlog-31", "incident", "api down"),
    ("backlog-32", "triage", "unclear ask"),
    ("backlog-33", "money", "duplicate charge"),
    ("backlog-34", "accounts", "locked login"),
    ("backlog-35", "incident", "api down"),
    ("backlog-36", "triage", "unclear ask"),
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
    return 'backlog'
