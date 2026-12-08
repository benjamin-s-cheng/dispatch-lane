import os
import tempfile
import unittest

from lane.classify import PolicyBook, classify, scrub
from lane.config import policy_path
from lane.flow import handle
from lane.jobs import JobQueue, work_once
from lane.policy import limits_for


class ScrubTests(unittest.TestCase):
    def test_password_is_not_repeated(self):
        cleaned = scrub("my password is hunter2 and I am locked out")
        self.assertNotIn("hunter2", cleaned)
        self.assertIn("[redacted]", cleaned)


class ClassifyTests(unittest.TestCase):
    def setUp(self):
        self.book = PolicyBook(policy_path())

    def test_billing(self):
        result = classify("I was charged twice on the April invoice", self.book)
        self.assertEqual(result["intent"], "billing")

    def test_unknown(self):
        result = classify("what is the weather in the shop", self.book)
        self.assertEqual(result["intent"], "other")


class PolicyTests(unittest.TestCase):
    def test_billing_cannot_promise_money(self):
        book = PolicyBook(policy_path())
        decision = limits_for("billing", book)
        self.assertIn("promise a refund", decision["must_not"])
        self.assertFalse(decision["queue"])

    def test_outage_is_queued(self):
        book = PolicyBook(policy_path())
        self.assertTrue(limits_for("outage", book)["queue"])


class FlowTests(unittest.TestCase):
    def test_outage_creates_a_job_the_worker_can_note(self):
        folder = tempfile.mkdtemp()
        queue = JobQueue(os.path.join(folder, "lane.sqlite"))
        result = handle("the status page says the api is down", queue=queue)
        self.assertEqual(result["intent"], "outage")
        self.assertIsNotNone(result["job_id"])
        self.assertIn("don't have a time", result["reply"])
        self.assertIn("invent an ETA", result["reply"])
        noted = work_once(queue, os.path.join(folder, "oncall.log"))
        self.assertEqual(noted, result["job_id"])
        self.assertEqual(queue.list_all()[0]["status"], "noted")
        queue.close()


if __name__ == "__main__":
    unittest.main()
