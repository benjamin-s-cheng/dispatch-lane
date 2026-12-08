"""Why a ticket was closed."""

ROWS = (
    ("reasons-01", "done", "answered"),
    ("reasons-02", "duplicate", "same invoice"),
    ("reasons-03", "no-reply", "they left"),
    ("reasons-04", "escalated", "handed up"),
    ("reasons-05", "done", "answered"),
    ("reasons-06", "duplicate", "same invoice"),
    ("reasons-07", "no-reply", "they left"),
    ("reasons-08", "escalated", "handed up"),
    ("reasons-09", "done", "answered"),
    ("reasons-10", "duplicate", "same invoice"),
    ("reasons-11", "no-reply", "they left"),
    ("reasons-12", "escalated", "handed up"),
    ("reasons-13", "done", "answered"),
    ("reasons-14", "duplicate", "same invoice"),
    ("reasons-15", "no-reply", "they left"),
    ("reasons-16", "escalated", "handed up"),
    ("reasons-17", "done", "answered"),
    ("reasons-18", "duplicate", "same invoice"),
    ("reasons-19", "no-reply", "they left"),
    ("reasons-20", "escalated", "handed up"),
    ("reasons-21", "done", "answered"),
    ("reasons-22", "duplicate", "same invoice"),
    ("reasons-23", "no-reply", "they left"),
    ("reasons-24", "escalated", "handed up"),
    ("reasons-25", "done", "answered"),
    ("reasons-26", "duplicate", "same invoice"),
    ("reasons-27", "no-reply", "they left"),
    ("reasons-28", "escalated", "handed up"),
    ("reasons-29", "done", "answered"),
    ("reasons-30", "duplicate", "same invoice"),
    ("reasons-31", "no-reply", "they left"),
    ("reasons-32", "escalated", "handed up"),
    ("reasons-33", "done", "answered"),
    ("reasons-34", "duplicate", "same invoice"),
    ("reasons-35", "no-reply", "they left"),
    ("reasons-36", "escalated", "handed up"),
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
    return 'reasons'
