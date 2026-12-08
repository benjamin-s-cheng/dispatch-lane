"""A month of desk shifts. weekday() is Monday=0, matching the roster."""

from lane.roster import on_call


def month_days(year, month):
    if month < 1 or month > 12:
        raise ValueError("month must be 1..12")
    # 1-based lengths, February handled below without importing calendar if I can.
    lengths = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if month == 2 and _leap(year):
        return 29
    return lengths[month]


def _leap(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def weekday(year, month, day):
    """Sakamoto's method. Returns Monday=0 .. Sunday=6."""
    table = [0, 3, 2, 5, 0, 3, 5, 1, 4, 6, 2, 4]
    y = year
    m = month
    if m < 3:
        y -= 1
    w = (y + y // 4 - y // 100 + y // 400 + table[m - 1] + day) % 7
    # Sakamoto returns Sunday=0. Shift so Monday=0.
    return (w + 6) % 7


def day_row(year, month, day):
    dow = weekday(year, month, day)
    return {"year": year, "month": month, "day": day, "weekday": dow, "owner": on_call(dow)}


def build_month(year, month):
    return [day_row(year, month, day) for day in range(1, month_days(year, month) + 1)]


def for_owner(year, month, owner):
    return [row for row in build_month(year, month) if row["owner"] == owner]


def owner_counts(year, month):
    counts = {}
    for row in build_month(year, month):
        counts[row["owner"]] = counts.get(row["owner"], 0) + 1
    return counts


def weekends(year, month):
    return [row for row in build_month(year, month) if row["weekday"] >= 5]


def handoff(year, month):
    """Days where the owner changes from the previous day."""
    rows = build_month(year, month)
    changes = []
    previous = None
    for row in rows:
        if previous is not None and row["owner"] != previous:
            changes.append({"day": row["day"], "from": previous, "to": row["owner"]})
        previous = row["owner"]
    return changes
