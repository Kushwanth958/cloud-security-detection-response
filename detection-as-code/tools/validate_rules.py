#!/usr/bin/env python3
"""Opinionated quality gate for repository Sigma rules."""

from __future__ import annotations

import argparse
import sys
import uuid
from pathlib import Path

import yaml

REQUIRED = {"title", "id", "status", "description", "author", "date", "logsource", "detection", "level"}
LEVELS = {"informational", "low", "medium", "high", "critical"}


def validate_rule(path: Path, seen_ids: set[str]) -> list[str]:
    errors: list[str] = []
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as exc:
        return [f"{path}: cannot parse YAML: {exc}"]
    if not isinstance(data, dict):
        return [f"{path}: document must be a mapping"]

    missing = sorted(REQUIRED - data.keys())
    if missing:
        errors.append(f"{path}: missing fields: {', '.join(missing)}")

    rule_id = str(data.get("id", ""))
    try:
        uuid.UUID(rule_id)
    except ValueError:
        errors.append(f"{path}: id must be a valid UUID")
    if rule_id in seen_ids:
        errors.append(f"{path}: duplicate id {rule_id}")
    seen_ids.add(rule_id)

    if data.get("level") not in LEVELS:
        errors.append(f"{path}: unsupported level {data.get('level')!r}")
    detection = data.get("detection", {})
    if not isinstance(detection, dict) or "condition" not in detection:
        errors.append(f"{path}: detection.condition is required")
    tags = data.get("tags", [])
    if not any(str(tag).startswith("attack.t") for tag in tags):
        errors.append(f"{path}: at least one MITRE ATT&CK technique tag is required")
    return errors


def validate_tree(root: Path) -> list[str]:
    files = sorted([*root.rglob("*.yml"), *root.rglob("*.yaml")])
    if not files:
        return [f"{root}: no YAML rules found"]
    errors: list[str] = []
    seen_ids: set[str] = set()
    for path in files:
        errors.extend(validate_rule(path, seen_ids))
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("rules", type=Path)
    args = parser.parse_args()
    errors = validate_tree(args.rules)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Validation passed: {args.rules}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

