import json
import re

SECRET = re.compile(r"(password|api[_ -]?key|secret|token)\s*(is|=|:)\s*\S+", re.I)


class PolicyBook:
    """Loaded from data/policies.json. Cues are plain words, on purpose."""

    def __init__(self, path):
        with open(path, "r", encoding="utf-8") as handle:
            self.book = json.load(handle)

    def names(self):
        return [name for name in self.book.keys() if name != "other"]

    def entry(self, intent):
        return self.book.get(intent) or self.book["other"]


def scrub(text):
    return SECRET.sub("[redacted]", text or "")


def classify(text, book):
    lowered = scrub(text).lower()
    scores = []
    for name in book.names():
        cues = book.entry(name).get("cues", [])
        score = sum(1 for cue in cues if cue in lowered)
        if score:
            scores.append((score, name))
    if not scores:
        return {"intent": "other", "confidence": 0.2, "text": scrub(text)}
    scores.sort(reverse=True)
    best = scores[0]
    confidence = min(0.95, 0.45 + 0.15 * best[0])
    return {"intent": best[1], "confidence": round(confidence, 2), "text": scrub(text)}
