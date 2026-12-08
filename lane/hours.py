"""Desk hours. Weekday numbers match datetime.date.weekday (Monday is 0)."""

HOURS = {
    0: (9, 17),
    1: (9, 17),
    2: (9, 17),
    3: (9, 17),
    4: (9, 15),
    5: None,
    6: None,
}


def shift(weekday):
    if weekday not in HOURS:
        raise ValueError("weekday must be 0..6")
    return HOURS[weekday]


def is_open(weekday, hour):
    window = shift(weekday)
    if window is None:
        return False
    start, end = window
    return start <= hour < end


def next_open(weekday, hour):
    """The next hour the desk is open, possibly later this week. None if nothing in 8 days."""
    for step in range(0, 8):
        day = (weekday + step) % 7
        window = shift(day)
        if window is None:
            continue
        start, end = window
        if step == 0 and hour < end:
            return {"weekday": day, "hour": start if hour < start else hour, "open": hour >= start}
        if step > 0:
            return {"weekday": day, "hour": start, "open": False}
    return None


def closed_reply(weekday, hour):
    nxt = next_open(weekday, hour)
    if is_open(weekday, hour):
        return None
    if nxt is None:
        return "The desk is closed."
    return "The desk is closed. Next open slot is weekday %d at %02d:00." % (nxt["weekday"], nxt["hour"])
