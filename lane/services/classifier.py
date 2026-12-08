from lane.classify import PolicyBook, classify
from lane.config import policy_path, port
from lane.httputil import serve

BOOK = PolicyBook(policy_path())


def main():
    def health(_payload):
        return {"ok": True, "intents": BOOK.names()}

    def guess(payload):
        return classify(payload.get("text", ""), BOOK)

    serve({("GET", "/health"): health, ("POST", "/classify"): guess}, port(8201))


if __name__ == "__main__":
    main()
