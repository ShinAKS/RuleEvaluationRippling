from __future__ import annotations

from pathlib import Path

import yaml

from .base import PerExpenseRule, TripRule
from .config_rules import FieldBlocklistRule, ThresholdRule, TripAggregateThresholdRule

# Maps the `type` key in YAML to the concrete strategy class.
# Add a new entry here to support a new rule type — no other changes needed.
RULE_TYPE_REGISTRY: dict[str, type] = {
    "threshold": ThresholdRule,
    "field_blocklist": FieldBlocklistRule,
    "trip_aggregate_threshold": TripAggregateThresholdRule,
}


def _build_rule(rule_def: dict) -> PerExpenseRule | TripRule:
    rule_def = dict(rule_def)  # avoid mutating the parsed config
    rule_type = rule_def.pop("type")
    cls = RULE_TYPE_REGISTRY[rule_type]
    return cls(**rule_def)


def load_rules(config_path: str | Path) -> tuple[list[PerExpenseRule], list[TripRule]]:
    with open(config_path) as f:
        config = yaml.safe_load(f)

    per_expense_rules = [_build_rule(r) for r in config.get("per_expense_rules", [])]
    trip_rules = [_build_rule(r) for r in config.get("trip_rules", [])]

    return per_expense_rules, trip_rules
