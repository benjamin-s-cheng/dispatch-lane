import json
import os
import tempfile
import unittest

from lane.classify import PolicyBook
from lane.config import ROOT, policy_path
from lane.deskbook import extract_entities, fill_macro, load_macros, primary_and_secondary, redact
from lane.tickets import TicketBook, TicketError, apply_move, breach_list, sla_state, tally


class EntityTests(unittest.TestCase):
    def test_invoice_amount_and_card(self):
        text = "INV-2041 was charged $18.00 on card 4242424242424242 email me a@desk.test"
        entities = extract_entities(text)
        self.assertEqual(entities["invoices"], ["INV-2041"])
        self.assertEqual(entities["amounts"], ["$18.00"])
        self.assertIn("a@desk.test", entities["emails"])
        cleaned = redact(text)
        self.assertNotIn("4242424242424242", cleaned)
        self.assertIn("[card]", cleaned)
        self.assertIn("[email]", cleaned)

    def test_macro_fills_the_invoice(self):
        macros = load_macros(os.path.join(ROOT, "data", "macros.json"))
        filled = fill_macro("billing", "Please look at INV-2041 for $18.00", macros)
        self.assertIn("INV-2041", filled["text"])
        self.assertIn("$18.00", filled["text"])
        self.assertNotIn("{invoice}", filled["text"])


class IntentTests(unittest.TestCase):
    def test_two_real_intents_both_show(self):
        book = PolicyBook(policy_path())
        ranked = primary_and_secondary("I cannot login and the invoice INV-1990 looks wrong", book)
        names = {item["intent"] for item in ranked["ranked"]}
        self.assertIn("access", names)
        self.assertIn("billing", names)
        self.assertIsNotNone(ranked["secondary"])


class TicketTests(unittest.TestCase):
    def test_illegal_move_is_rejected(self):
        folder = tempfile.mkdtemp()
        book = TicketBook(os.path.join(folder, "tickets.sqlite"))
        ticket = book.create("outage", "api is down", opened_at=0)
        with self.assertRaises(TicketError):
            book.move(ticket["id"], "waiting")
        moved = book.move(ticket["id"], "triaged", note="paged")
        self.assertEqual(moved["status"], "triaged")
        self.assertEqual(len(book.audit_log(ticket["id"])), 2)
        book.close()

    def test_sla_breach_and_tally(self):
        ticket = {
            "id": "T-1",
            "intent": "outage",
            "status": "triaged",
            "opened_at": 0,
            "history": [],
        }
        self.assertEqual(sla_state(ticket, 30 * 60), "ok")
        self.assertEqual(sla_state(ticket, 50 * 60), "due")
        self.assertEqual(sla_state(ticket, 2 * 3600), "breached")
        closed = apply_move(ticket, "escalated", now=10)
        closed = apply_move(closed, "closed", now=20)
        self.assertEqual(sla_state(closed, 99999), "closed")
        counts = tally([ticket, closed])
        self.assertEqual(counts["open"], 1)
        self.assertEqual(len(breach_list([ticket, closed], 2 * 3600)), 1)

    def test_samples_match_their_labels(self):
        book = PolicyBook(policy_path())
        path = os.path.join(ROOT, "data", "samples.json")
        with open(path, "r", encoding="utf-8") as handle:
            samples = json.load(handle)
        for sample in samples:
            ranked = primary_and_secondary(sample["text"], book)
            self.assertEqual(ranked["primary"]["intent"], sample["intent"], sample["id"])


if __name__ == "__main__":
    unittest.main()
