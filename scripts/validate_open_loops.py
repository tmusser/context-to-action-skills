#!/usr/bin/env python3
"""Check structural invariants in curated open-loop transition fixtures.

This is not an entailment checker or a live assistant evaluation.
"""
from copy import deepcopy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATUSES = {"unconfirmed", "open", "resolved", "superseded", "abandoned"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate_case(case):
    sources = case["sources"]
    new_sources = set(case["new_sources"])
    require(new_sources <= sources.keys(), "unknown new source")
    prior = {row["id"]: row for row in case["prior"]}
    expected = {row["id"]: row for row in case["expected"]}
    require(len(prior) == len(case["prior"]), "duplicate prior ID")
    require(len(expected) == len(case["expected"]), "duplicate expected ID")
    require(prior.keys() <= expected.keys(), "prior entry dropped")
    for key, row in expected.items():
        require(row["status"] in STATUSES, "unknown status")
        require(row["anchor"] in sources, "unknown original anchor")
        if key not in prior:
            require(row["anchor"] in new_sources, "new item lacks new source")
            continue
        old = prior[key]
        require(row["anchor"] == old["anchor"], "original anchor changed")
        changed = any(row.get(field) != old.get(field) for field in ("status", "due", "owner", "replacement_id"))
        if changed:
            require(row.get("change_anchor") in new_sources, "change lacks new evidence anchor")
        if row["status"] == "superseded":
            replacement = row.get("replacement_id")
            require(replacement in expected and replacement != key, "missing replacement ID")


def validate_fixtures():
    fixtures = sorted((ROOT / "examples/open-loop-fixtures").glob("*.json"))
    require(bool(fixtures), "no open-loop fixtures")
    for path in fixtures:
        case = json.loads(path.read_text(encoding="utf-8"))
        validate_case(case)
    # Curated regression: an extension request is not approval, a silent
    # obligation survives, and a request remains unconfirmed until acceptance.
    case = json.loads((ROOT / "examples/open-loop-fixtures/carry-forward.json").read_text(encoding="utf-8"))
    expected = {row["id"]: row for row in case["expected"]}
    require(expected["OL-001"]["due"] == "Friday", "unapproved extension")
    require(expected["OL-002"]["status"] == "resolved", "completion not reflected")
    require(expected["OL-003"]["status"] == "open", "acceptance not reflected")
    require(expected["OL-004"]["status"] == "open", "silence treated as closure")
    for defect in ("drop", "duplicate", "unsupported_closure"):
        bad = deepcopy(case)
        if defect == "drop":
            bad["expected"].pop()
        elif defect == "duplicate":
            bad["expected"].append(deepcopy(bad["expected"][0]))
        else:
            bad["expected"][-1]["status"] = "resolved"
        try:
            validate_case(bad)
        except ValueError:
            continue
        raise ValueError("negative fixture accepted: " + defect)
    print("validate_open_loops.py passed")


if __name__ == "__main__":
    validate_fixtures()
