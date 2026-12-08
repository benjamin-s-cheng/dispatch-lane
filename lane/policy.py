def limits_for(intent, book):
    entry = book.entry(intent)
    return {
        "intent": intent if intent in book.book else "other",
        "may": list(entry.get("may", [])),
        "must_not": list(entry.get("must_not", [])),
        "queue": intent == "outage",
    }
