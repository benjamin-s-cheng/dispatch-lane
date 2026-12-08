"""Fill a reply skeleton. Slots are {name}. Missing slots stay visible so I notice."""

import re

SLOT = re.compile(r"\{([a-z_][a-z0-9_]*)\}")


def slots_in(template):
    return SLOT.findall(template or "")


def fill(template, values, blank="(missing)"):
    def replace(match):
        key = match.group(1)
        if key not in values or values[key] in (None, ""):
            return blank
        return str(values[key])

    return SLOT.sub(replace, template or "")


def missing(template, values):
    return [name for name in slots_in(template) if name not in values or values[name] in (None, "")]


def complete(template, values):
    return not missing(template, values)


def choose(options, key, default="other"):
    """options is a dict of intent -> template."""
    if key in options:
        return options[key]
    return options.get(default, "")


def render_choice(options, key, values, default="other"):
    template = choose(options, key, default=default)
    return {
        "template": template,
        "text": fill(template, values),
        "missing": missing(template, values),
        "complete": complete(template, values),
    }


LIBRARY = {
    "billing": "I can point at {invoice} for {amount}. I can't refund from chat.",
    "access": "Reset is on the account page. Lockout clears in {minutes} minutes.",
    "outage": "Wrote down {service}. No time estimate.",
    "other": "I don't have a lane for {topic} yet.",
}


def reply_for(intent, values):
    return render_choice(LIBRARY, intent, values)


def preview_all(values):
    return {intent: reply_for(intent, values)["text"] for intent in LIBRARY}


def validate_library(library):
    problems = []
    for name, template in library.items():
        if not template.strip():
            problems.append({"intent": name, "problem": "empty"})
        if "{" in template and not slots_in(template):
            problems.append({"intent": name, "problem": "broken slot"})
    return problems


def merge_values(base, extra):
    merged = dict(base or {})
    for key, value in (extra or {}).items():
        if value not in (None, ""):
            merged[key] = value
    return merged
