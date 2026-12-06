#!/usr/bin/env python3
"""Print action counts and addresses, never Terraform attribute values."""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path


def classify(actions):
    actions = set(actions or [])
    if actions == {"no-op"}:
        return "no-op"
    if actions == {"create"}:
        return "create"
    if actions == {"update"}:
        return "update"
    if actions == {"delete"}:
        return "delete"
    if actions == {"read"}:
        return "read"
    if actions == {"create", "delete"}:
        return "replace"
    return "other"


def summarize(data):
    if not isinstance(data, dict):
        raise ValueError("Expected a Terraform plan JSON object")
    entries = []
    for item in data.get("resource_changes") or []:
        address = str(item.get("address") or "unknown")
        actions = (item.get("change") or {}).get("actions") or []
        entries.append((address, classify(actions)))
    return sorted(entries, key=lambda x: (x[1], x[0]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan_json", help="Terraform show -json output, or - for stdin")
    args = parser.parse_args()
    try:
        if args.plan_json == "-":
            data = json.load(sys.stdin)
        else:
            data = json.loads(Path(args.plan_json).read_text(encoding="utf-8"))
        entries = summarize(data)
    except (ValueError, json.JSONDecodeError, OSError) as exc:
        parser.exit(2, f"Unable to read plan JSON: {exc}\n")

    counts = Counter(action for _, action in entries)
    print("Terraform resource action summary (no attribute values):")
    for category in ("create", "update", "replace", "delete", "read", "no-op", "other"):
        print(f"  {category}: {counts[category]}")
    print("Resource addresses and action categories:")
    for address, category in entries:
        print(f"  {category:<7} {address}")
    risky = counts["replace"] + counts["delete"]
    if risky:
        print(f"Review required: {risky} replace/delete operation(s) detected.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
