from __future__ import annotations

import operator as op
from decimal import Decimal

from ..models.expense import Expense
from .base import PerExpenseRule, TripRule

OPERATORS: dict[str, object] = {
    ">": op.gt,
    ">=": op.ge,
    "<": op.lt,
    "<=": op.le,
    "==": op.eq,
    "!=": op.ne,
}


def _get_field(expense: Expense, field: str):
    return getattr(expense, field)


def _coerce(value, actual):
    """Match value type to the actual field value for safe comparison."""
    if isinstance(actual, Decimal):
        return Decimal(str(value))
    return value


class ThresholdRule(PerExpenseRule):
    """
    Flags an expense when `field operator value` is True.

    Optional `when` dict applies the rule only when a precondition holds:
        when: {field: vendor_type, value: restaurant}
    """

    def __init__(
        self,
        name: str,
        field: str,
        operator: str,
        value: float | int,
        when: dict | None = None,
    ) -> None:
        self._name = name
        self.field = field
        self.op_fn = OPERATORS[operator]
        self.raw_value = value
        self.when = when

    @property
    def name(self) -> str:
        return self._name

    def evaluate(self, expense: Expense) -> bool:
        if self.when:
            actual_condition = _get_field(expense, self.when["field"])
            if actual_condition != self.when["value"]:
                return True  # precondition not met — rule does not apply

        actual = _get_field(expense, self.field)
        return not self.op_fn(actual, _coerce(self.raw_value, actual))


class FieldBlocklistRule(PerExpenseRule):
    """Flags an expense when `field` value appears in `blocked_values`."""

    def __init__(self, name: str, field: str, blocked_values: list[str]) -> None:
        self._name = name
        self.field = field
        self.blocked = set(blocked_values)

    @property
    def name(self) -> str:
        return self._name

    def evaluate(self, expense: Expense) -> bool:
        return _get_field(expense, self.field) not in self.blocked


class TripAggregateThresholdRule(TripRule):
    """
    Sums `amount_usd` across a trip and flags all contributing expenses
    when the total breaches the threshold.

    Optional `filter_field`/`filter_value` restricts which expenses are summed
    (e.g. only restaurant expenses for a meal cap).
    Flagged expense ids are limited to the filtered subset.
    """

    def __init__(
        self,
        name: str,
        operator: str,
        value: float | int,
        filter_field: str | None = None,
        filter_value: str | None = None,
    ) -> None:
        self._name = name
        self.op_fn = OPERATORS[operator]
        self.threshold = Decimal(str(value))
        self.filter_field = filter_field
        self.filter_value = filter_value

    @property
    def name(self) -> str:
        return self._name

    def evaluate(self, expenses: list[Expense]) -> set[str]:
        if self.filter_field:
            target = [e for e in expenses if _get_field(e, self.filter_field) == self.filter_value]
        else:
            target = expenses

        total = sum(e.amount_usd for e in target)
        if self.op_fn(total, self.threshold):
            return {e.expense_id for e in target}
        return set()
