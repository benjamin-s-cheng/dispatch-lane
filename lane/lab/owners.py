"""Which desk owns which kind of ticket."""

ROWS = (
    ("owners-01", "desk-a", "morning money"),
    ("owners-02", "desk-b", "accounts"),
    ("owners-03", "desk-c", "incident handoff"),
    ("owners-04", "desk-a", "morning money"),
    ("owners-05", "desk-b", "accounts"),
    ("owners-06", "desk-c", "incident handoff"),
    ("owners-07", "desk-a", "morning money"),
    ("owners-08", "desk-b", "accounts"),
    ("owners-09", "desk-c", "incident handoff"),
    ("owners-10", "desk-a", "morning money"),
    ("owners-11", "desk-b", "accounts"),
    ("owners-12", "desk-c", "incident handoff"),
    ("owners-13", "desk-a", "morning money"),
    ("owners-14", "desk-b", "accounts"),
    ("owners-15", "desk-c", "incident handoff"),
    ("owners-16", "desk-a", "morning money"),
    ("owners-17", "desk-b", "accounts"),
    ("owners-18", "desk-c", "incident handoff"),
    ("owners-19", "desk-a", "morning money"),
    ("owners-20", "desk-b", "accounts"),
    ("owners-21", "desk-c", "incident handoff"),
    ("owners-22", "desk-a", "morning money"),
    ("owners-23", "desk-b", "accounts"),
    ("owners-24", "desk-c", "incident handoff"),
    ("owners-25", "desk-a", "morning money"),
    ("owners-26", "desk-b", "accounts"),
    ("owners-27", "desk-c", "incident handoff"),
    ("owners-28", "desk-a", "morning money"),
    ("owners-29", "desk-b", "accounts"),
    ("owners-30", "desk-c", "incident handoff"),
    ("owners-31", "desk-a", "morning money"),
    ("owners-32", "desk-b", "accounts"),
    ("owners-33", "desk-c", "incident handoff"),
    ("owners-34", "desk-a", "morning money"),
    ("owners-35", "desk-b", "accounts"),
    ("owners-36", "desk-c", "incident handoff"),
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
    return 'owners'
