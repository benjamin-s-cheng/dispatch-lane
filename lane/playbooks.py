"""Step lists for a lane. Macros are one sentence. A playbook is the whole pass."""

PLAYBOOKS = {
    "billing": [
        {"id": "file", "text": "Open {invoice} in the April folder."},
        {"id": "amount", "text": "Check the charge matches {amount}."},
        {"id": "duplicate", "text": "If it is a duplicate, mark it. Do not refund from chat."},
        {"id": "handback", "text": "Tell them a person will look at the file."},
    ],
    "access": [
        {"id": "reset", "text": "Point at the reset link. Do not ask for the password."},
        {"id": "lock", "text": "A lock clears after 15 minutes. Say that and stop."},
        {"id": "contact", "text": "If they left a mail address, confirm {email} without repeating secrets."},
    ],
    "outage": [
        {"id": "ack", "text": "Acknowledge the report. Do not invent an ETA."},
        {"id": "write", "text": "Write the wording down for the on-call note."},
        {"id": "status", "text": "Do not claim the service is healthy."},
    ],
    "other": [
        {"id": "ask", "text": "Ask what they need in one sentence."},
    ],
}


def steps_for(intent):
    return list(PLAYBOOKS.get(intent) or PLAYBOOKS["other"])


def render_step(step, entities):
    values = {
        "invoice": ", ".join(entities.get("invoices") or []) or "the invoice",
        "amount": ", ".join(entities.get("amounts") or []) or "the amount",
        "email": ", ".join(entities.get("emails") or []) or "the address on file",
    }
    return step["text"].format(**values)


def progress(intent, done, entities=None):
    entities = entities or {}
    rows = []
    remaining = None
    for step in steps_for(intent):
        state = "done" if step["id"] in done else "open"
        if state == "open" and remaining is None:
            remaining = step["id"]
            state = "current"
        rows.append({"id": step["id"], "state": state, "text": render_step(step, entities)})
    return {"intent": intent, "steps": rows, "current": remaining, "finished": remaining is None}


def advance(intent, done, step_id):
    ids = [step["id"] for step in steps_for(intent)]
    if step_id not in ids:
        raise ValueError("no step %s on %s" % (step_id, intent))
    if done and ids.index(step_id) > len(done):
        # Allow completing the current step only. Skipping ahead hides a missed check.
        expected = ids[len([item for item in done if item in ids])]
        if step_id != expected:
            raise ValueError("next step is %s" % expected)
    if step_id in done:
        return list(done)
    return list(done) + [step_id]
