import sys

from lane.flow import handle
from lane.jobs import JobQueue, work_once
from lane.config import db_path, log_path


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] in ("-h", "--help"):
        print("usage: python -m lane.cli reply <text> | jobs | work")
        return 0
    if argv[0] == "reply":
        text = " ".join(argv[1:]).strip()
        if not text:
            print("reply needs text", file=sys.stderr)
            return 2
        result = handle(text)
        print(result["reply"])
        print("intent=%s confidence=%s job=%s" % (result["intent"], result["confidence"], result["job_id"]))
        return 0
    if argv[0] == "jobs":
        for job in JobQueue(db_path()).list_all():
            print("%s %s %s" % (job["id"], job["status"], job["text"]))
        return 0
    if argv[0] == "work":
        done = work_once(JobQueue(db_path()), log_path())
        print(done or "idle")
        return 0
    print("unknown command", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
