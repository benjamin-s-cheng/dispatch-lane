import os

from lane.config import ROOT, port
from lane.deskbook import fill_macro, load_macros, primary_and_secondary, queue_name
from lane.classify import PolicyBook
from lane.config import policy_path
from lane.httputil import serve
from lane.tickets import TicketBook, breach_list, sla_state, tally

BOOK = PolicyBook(policy_path())
MACROS = load_macros(os.path.join(ROOT, "data", "macros.json"))
TICKETS = None


def _tickets():
    global TICKETS
    if TICKETS is None:
        path = os.environ.get("LANE_TICKETS", os.path.join(ROOT, "var", "tickets.sqlite"))
        TICKETS = TicketBook(path)
    return TICKETS


def main():
    def health(_payload):
        return {"ok": True, "open": tally(_tickets().list_all())["open"]}

    def open_ticket(payload):
        text = payload.get("text") or ""
        ranked = primary_and_secondary(text, BOOK)
        intent = payload.get("intent") or ranked["primary"]["intent"]
        filled = fill_macro(intent, text, MACROS)
        ticket = _tickets().create(intent, text, reply=filled["text"])
        return {
            "ticket": ticket,
            "queue": queue_name(intent),
            "ranked": ranked,
            "macro": filled,
        }

    def move(payload):
        updated = _tickets().move(payload["id"], payload["to"], note=payload.get("note") or "")
        return {"ticket": updated, "sla": sla_state(updated, updated["updated_at"])}

    def summary(payload):
        now = float(payload.get("now") or 0) or __import__("time").time()
        tickets = _tickets().list_all()
        return {"tally": tally(tickets), "breached": [item["id"] for item in breach_list(tickets, now)]}

    serve(
        {
            ("GET", "/health"): health,
            ("POST", "/open"): open_ticket,
            ("POST", "/move"): move,
            ("POST", "/summary"): summary,
        },
        port(8205),
    )


if __name__ == "__main__":
    main()
