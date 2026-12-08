import time

from lane.config import db_path, log_path
from lane.jobs import JobQueue, work_once


def main():
    queue = JobQueue(db_path())
    print("worker polling %s" % queue.path, flush=True)
    while True:
        work_once(queue, log_path())
        time.sleep(1.0)


if __name__ == "__main__":
    main()
