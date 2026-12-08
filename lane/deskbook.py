"""Entities, macros, and the bits the classifier should not invent."""

import json
import re

from lane.classify import scrub

INVOICE = re.compile(r"\bINV-\d+\b", re.I)
MONEY = re.compile(r"\$\d+(?:\.\d{2})?")
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
CARD = re.compile(r"\b(?:\d[ -]?){13,19}\b")


def extract_entities(text):
    clean = text or ""
    return {
        "invoices": [item.upper() for item in INVOICE.findall(clean)],
        "amounts": MONEY.findall(clean),
        "emails": EMAIL.findall(clean),
    }


def redact(text):
    cleaned = scrub(text or "")
    cleaned = CARD.sub("[card]", cleaned)
    cleaned = EMAIL.sub("[email]", cleaned)
    return cleaned


def render_macro(template, entities, fallback="(none)"):
    values = {
        "invoice": ", ".join(entities.get("invoices") or []) or fallback,
        "amount": ", ".join(entities.get("amounts") or []) or fallback,
        "email": ", ".join(entities.get("emails") or []) or fallback,
    }
    try:
        return template.format(**values)
    except KeyError as exc:
        raise ValueError("macro slot %s is not filled" % exc) from exc


def load_macros(path):
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def macro_for(intent, macros):
    return macros.get(intent) or macros.get("other") or "I don't have a macro for this yet."


def fill_macro(intent, text, macros):
    entities = extract_entities(redact(text))
    # Amounts and invoices are taken from the original so "$12.00" survives redaction.
    entities = extract_entities(text)
    return {
        "intent": intent,
        "entities": entities,
        "text": render_macro(macro_for(intent, macros), entities),
    }


def rank_intents(text, book):
    """Every intent with at least one cue, highest first. Ties keep book order."""
    lowered = redact(text).lower()
    scored = []
    for name in book.names():
        cues = book.entry(name).get("cues", [])
        score = sum(1 for cue in cues if cue in lowered)
        if score:
            scored.append({"intent": name, "score": score})
    scored.sort(key=lambda item: item["score"], reverse=True)
    if not scored:
        return [{"intent": "other", "score": 0}]
    return scored


def primary_and_secondary(text, book):
    ranked = rank_intents(text, book)
    primary = ranked[0]
    secondary = None
    if len(ranked) > 1 and ranked[1]["score"] >= primary["score"]:
        secondary = ranked[1]
    elif len(ranked) > 1 and ranked[1]["score"] >= max(1, primary["score"] - 0):
        # A second real hit is worth showing even when it is weaker.
        if ranked[1]["score"] > 0 and primary["intent"] != "other":
            secondary = ranked[1]
    return {"primary": primary, "secondary": secondary, "ranked": ranked}


def queue_name(intent):
    return {
        "billing": "money",
        "access": "accounts",
        "outage": "incident",
        "other": "triage",
    }.get(intent, "triage")
