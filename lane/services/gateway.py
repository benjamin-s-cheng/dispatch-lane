import os

from lane.config import port
from lane.httputil import get_json, post_json, serve

CLASSIFIER = os.environ.get("CLASSIFIER_URL", "http://127.0.0.1:8201")
POLICY = os.environ.get("POLICY_URL", "http://127.0.0.1:8202")
RESPONDER = os.environ.get("RESPONDER_URL", "http://127.0.0.1:8203")


def main():
    def health(_payload):
        parts = {}
        for name, base in (("classifier", CLASSIFIER), ("policy", POLICY), ("responder", RESPONDER)):
            try:
                parts[name] = get_json(base + "/health", timeout=2)
            except Exception as exc:
                parts[name] = {"ok": False, "error": str(exc)}
        return {"ok": all(item.get("ok") for item in parts.values()), "parts": parts}

    def message(payload):
        text = payload.get("text", "")
        guessed = post_json(CLASSIFIER + "/classify", {"text": text})
        decision = post_json(POLICY + "/check", {"intent": guessed["intent"]})
        drafted = post_json(
            RESPONDER + "/draft",
            {"text": guessed["text"], "decision": decision},
        )
        drafted["confidence"] = guessed["confidence"]
        return drafted

    serve({("GET", "/health"): health, ("POST", "/message"): message}, port(8200))


if __name__ == "__main__":
    main()
