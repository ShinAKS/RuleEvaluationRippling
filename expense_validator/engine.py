from collections import defaultdict

from .models.expense import Expense
from .models.result import ExpenseStatus, ValidationResult
from .rules.base import PerExpenseRule, TripRule


class RuleEngine:
    def __init__(
        self,
        per_expense_rules: list[PerExpenseRule],
        trip_rules: list[TripRule],
    ) -> None:
        self.per_expense_rules = per_expense_rules
        self.trip_rules = trip_rules

    def evaluate(self, expenses: list[Expense]) -> list[ValidationResult]:
        failures: dict[str, list[str]] = defaultdict(list)

        for expense in expenses:
            for rule in self.per_expense_rules:
                if not rule.evaluate(expense):
                    failures[expense.expense_id].append(rule.name)

        trips: dict[str, list[Expense]] = defaultdict(list)
        for expense in expenses:
            trips[expense.trip_id].append(expense)

        for trip_expenses in trips.values():
            for rule in self.trip_rules:
                for expense_id in rule.evaluate(trip_expenses):
                    failures[expense_id].append(rule.name)

        return [
            ValidationResult(
                expense_id=expense.expense_id,
                status=ExpenseStatus.INVALID if failures[expense.expense_id] else ExpenseStatus.VALID,
                failed_rules=failures[expense.expense_id],
            )
            for expense in expenses
        ]
