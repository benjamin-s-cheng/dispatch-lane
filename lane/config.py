import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def db_path():
    return os.environ.get("LANE_DB", os.path.join(ROOT, "var", "lane.sqlite"))


def policy_path():
    return os.environ.get("LANE_POLICIES", os.path.join(ROOT, "data", "policies.json"))


def log_path():
    return os.environ.get("LANE_LOG", os.path.join(ROOT, "var", "oncall.log"))


def port(default):
    return int(os.environ.get("PORT", str(default)))
