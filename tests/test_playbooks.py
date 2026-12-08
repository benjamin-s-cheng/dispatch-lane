import os
import tempfile
import unittest

from lane.deskbook import extract_entities
from lane.playbooks import advance, progress
from lane.threads import ThreadBook, weekly


class PlaybookTests(unittest.TestCase):
    def test_billing_walks_in_order(self):
        entities = extract_entities("INV-2041 for $18.00")
        state = progress("billing", [], entities)
        self.assertEqual(state["current"], "file")
        self.assertIn("INV-2041", state["steps"][0]["text"])
        done = advance("billing", [], "file")
        done = advance("billing", done, "amount")
        with self.assertRaises(ValueError):
            advance("billing", done, "handback")
        state = progress("billing", done, entities)
        self.assertEqual(state["current"], "duplicate")

    def test_unknown_intent_asks_one_question(self):
        state = progress("nope", [], {})
        self.assertEqual([step["id"] for step in state["steps"]], ["ask"])


class ThreadTests(unittest.TestCase):
    def test_transcript_and_weekly(self):
        book = ThreadBook(os.path.join(tempfile.mkdtemp(), "threads.sqlite"))
        thread_id = book.open("T-1", "April duplicate", created_at=10)
        book.post(thread_id, "them", "charged twice", created_at=11)
        book.post(thread_id, "desk", "I can look, I can't refund", created_at=12)
        body = " ".join(row["body"] for row in book.transcript(thread_id))
        self.assertIn("charged twice", body)
        self.assertEqual(book.for_ticket("T-1")[0]["id"], thread_id)
        text = weekly(
            [
                {"intent": "billing", "status": "closed", "opened_at": 5, "updated_at": 9},
                {"intent": "outage", "status": "new", "opened_at": 6, "updated_at": 6},
            ],
            0,
            10,
        )
        self.assertIn("opened 2, closed 1", text)
        self.assertIn("billing: 1", text)
        book.close()


if __name__ == "__main__":
    unittest.main()
