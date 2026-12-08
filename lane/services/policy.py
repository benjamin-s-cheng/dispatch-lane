from lane.classify import PolicyBook
from lane.config import policy_path, port
from lane.httputil import serve
from lane.policy import limits_for

BOOK = PolicyBook(policy_path())


def main():
    def health(_payload):
        return {"ok": True}

    def check(payload):
        return limits_for(payload.get("intent", "other"), BOOK)

    serve({("GET", "/health"): health, ("POST", "/check"): check}, port(8202))


if __name__ == "__main__":
    main()
