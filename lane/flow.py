from lane.classify import PolicyBook, classify, scrub
from lane.config import db_path, policy_path
from lane.jobs import JobQueue
from lane.policy import limits_for
from lane.respond import Responder


def handle(text, book=None, queue=None, responder=None):
    book = book or PolicyBook(policy_path())
    queue = queue or JobQueue(db_path())
    responder = responder or Responder()
    clean = scrub(text)
    guessed = classify(clean, book)
    decision = limits_for(guessed["intent"], book)
    drafted = responder.draft(clean, decision)
    job_id = None
    if decision.get("queue"):
        job_id = queue.enqueue(decision["intent"], clean)
    drafted["job_id"] = job_id
    drafted["confidence"] = guessed["confidence"]
    return drafted
