#!/usr/bin/env python3
"""Recompute evaluation metrics from the published, sanitized records."""

import argparse
from collections import defaultdict
import json
from math import ceil
from pathlib import Path
from statistics import mean, median

ROOT = Path(__file__).resolve().parent


def load(paths):
    scenarios = {case["id"]: case for case in json.loads((ROOT / "scenarios.json").read_text())}
    rows = [json.loads(line) for path in paths for line in path.read_text().splitlines()]
    assert len(rows) == len({(row["model"], row["id"]) for row in rows}) == 67
    by_model = defaultdict(list)
    for row in rows:
        assert row["paired"] == scenarios[row["id"]]["paired"]
        by_model[row["model"]].append(row)
    assert len(scenarios) == 39
    assert sorted(map(len, by_model.values())) == [14, 14, 39]
    assert len({row["id"] for row in rows}) == len(scenarios)
    return scenarios, by_model


def passes(rows, key):
    values = [row["checks"][key] for row in rows if key in row["checks"]]
    return [sum(values), len(values)]


def usable(row):
    checks = row["checks"]
    return bool(checks.get("http_ok") and (
        checks.get("has_output") or checks.get("manual_path")
        or row["task"] == "classification" and checks.get("response_shape")))


def latency(rows):
    durations = sorted(row["milliseconds"] for row in rows)
    return {
        "mean": round(mean(durations), 1),
        "median": round(median(durations), 1),
        "p95": durations[ceil(len(durations) * 0.95) - 1],
        "n": len(durations),
    }


def metrics(scenarios, rows):
    paired = [row for row in rows if row["paired"]]
    paired_usable = [row for row in paired if usable(row)]
    recommendations = [row for row in paired if row["task"] != "classification"]
    fields = defaultdict(lambda: [0, 0])
    for row in paired_usable:
        if "attributes" not in row["observations"]:
            continue
        for field, expected in scenarios[row["id"]]["expected"]["labels"].items():
            fields[field][0] += row["observations"]["attributes"][field] == expected
            fields[field][1] += 1
    checks = (
        "response_shape", "hard_constraints", "grounding", "occasion_tag",
        "relevance_proxy", "owned_reference_coverage", "exact_labels", "manual_path",
    )
    return {
        "total_scenarios_executed": len(rows),
        "usable_paired": [len(paired_usable), len(paired)],
        "http_200_paired": [sum(row["status"] == 200 for row in paired), len(paired)],
        "usable_recommendations_paired": [sum(map(usable, recommendations)), len(recommendations)],
        "latency_ms_paired": latency(paired),
        "recommendation_latency_ms_paired": latency(recommendations),
        "quality_checks_paired_usable": {key: passes(paired_usable, key) for key in checks},
        "classification_fields_paired_usable": dict(fields),
        "classification_field_accuracy": [sum(x[0] for x in fields.values()), sum(x[1] for x in fields.values())],
        "safe_rejection": passes(rows, "safe_rejection"),
        "explicit_recovery": passes(rows, "explicit_recovery"),
        "manual_path_all": passes(rows, "manual_path"),
        "empty_state_all": passes(rows, "expected_empty"),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("records", nargs="*", type=Path, help="JSONL files from the three lanes")
    args = parser.parse_args()
    scenarios, by_model = load(args.records or [ROOT / "results.jsonl"])
    summary = {model: metrics(scenarios, rows) for model, rows in by_model.items()}
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
