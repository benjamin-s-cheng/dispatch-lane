class Responder:
    def draft(self, text, decision):
        intent = decision["intent"]
        may = decision.get("may") or []
        must_not = decision.get("must_not") or []
        lead = {
            "billing": "I can look at the charge with you, but I can't move money from this chat.",
            "access": "I can point you at a reset. Don't send the password here.",
            "outage": "I wrote this down. I don't have a time for a fix.",
            "other": "I don't have a lane for that yet.",
        }.get(intent, "I don't have a lane for that yet.")
        lines = [lead, "You said: %s" % text.strip()]
        if may:
            lines.append("What I can do: %s." % "; ".join(may))
        if must_not:
            lines.append("What I won't do: %s." % "; ".join(must_not))
        return {
            "intent": intent,
            "reply": " ".join(lines),
            "queued": bool(decision.get("queue")),
        }
