import os
import tempfile
import unittest

from lane.customers import CustomerBook, attach_customer
from lane.roster import assign, board, find_tickets, on_call


class RosterTests(unittest.TestCase):
    def test_monday_owner_and_board(self):
        self.assertEqual(on_call(0), "desk-a")
        ticket = assign(
            {"id": "T-1", "intent": "outage", "status": "triaged", "text": "api down", "opened_at": 0},
            0,
        )
        self.assertEqual(ticket["owner"], "desk-a")
        self.assertEqual(ticket["queue"], "incident")
        columns = board([ticket], now=3 * 3600)
        self.assertEqual(columns[0]["breached"], 1)
        self.assertEqual(find_tickets([ticket], "api")[0]["id"], "T-1")
        with self.assertRaises(ValueError):
            on_call(9)


class CustomerTests(unittest.TestCase):
    def test_link_email_on_the_ticket(self):
        book = CustomerBook(os.path.join(tempfile.mkdtemp(), "people.sqlite"))
        email = attach_customer(book, {"id": "T-9"}, "write me at ada@bench.test about INV-1", "bench")
        self.assertEqual(email, "ada@bench.test")
        found = book.for_email("ada@bench.test")
        self.assertEqual(found["tickets"], ["T-9"])
        self.assertIsNone(attach_customer(book, {"id": "T-2"}, "no address here", "bench"))
        book.close()


if __name__ == "__main__":
    unittest.main()
