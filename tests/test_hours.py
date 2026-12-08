import unittest

from lane.duplicates import groups, invoice_key, should_escalate
from lane.hours import closed_reply, is_open, next_open


class HoursTests(unittest.TestCase):
    def test_friday_closes_early_and_weekend_is_shut(self):
        self.assertTrue(is_open(0, 9))
        self.assertFalse(is_open(0, 17))
        self.assertTrue(is_open(4, 14))
        self.assertFalse(is_open(4, 15))
        self.assertFalse(is_open(5, 11))
        nxt = next_open(5, 12)
        self.assertEqual(nxt["weekday"], 0)
        self.assertEqual(nxt["hour"], 9)
        self.assertIn("closed", closed_reply(5, 12))
        self.assertIsNone(closed_reply(1, 10))


class DuplicateTests(unittest.TestCase):
    def test_same_invoice_keeps_the_older_ticket(self):
        tickets = [
            {"id": "T-2", "text": "again INV-2041", "opened_at": 5, "intent": "billing", "status": "new"},
            {"id": "T-1", "text": "first INV-2041 please", "opened_at": 1, "intent": "billing", "status": "new"},
            {"id": "T-3", "text": "something else", "opened_at": 2, "intent": "other", "status": "new"},
        ]
        found = groups(tickets)
        self.assertEqual(invoice_key("inv-2041"), "INV-2041")
        self.assertEqual(found[0]["keep"], "T-1")
        self.assertEqual(found[0]["merge"], ["T-2"])

    def test_breached_outage_escalates(self):
        ticket = {"id": "T-9", "intent": "outage", "status": "triaged", "opened_at": 0}
        self.assertFalse(should_escalate(ticket, 30 * 60))
        self.assertTrue(should_escalate(ticket, 2 * 3600))
        ticket["status"] = "escalated"
        self.assertFalse(should_escalate(ticket, 2 * 3600))


if __name__ == "__main__":
    unittest.main()
