from decimal import Decimal

from ..models.enums import ExpenseType, VendorType
from ..models.expense import Expense
from .base import PerExpenseRule


class NoRestaurantOver75(PerExpenseRule):
    @property
    def name(self) -> str:
        return "NoRestaurantOver75"

    def evaluate(self, expense: Expense) -> bool:
        if expense.vendor_type == VendorType.RESTAURANT:
            return expense.amount_usd <= Decimal("75")
        return True


class NoAirfare(PerExpenseRule):
    @property
    def name(self) -> str:
        return "NoAirfare"

    def evaluate(self, expense: Expense) -> bool:
        return expense.expense_type != ExpenseType.AIRFARE


class NoEntertainment(PerExpenseRule):
    @property
    def name(self) -> str:
        return "NoEntertainment"

    def evaluate(self, expense: Expense) -> bool:
        return expense.expense_type != ExpenseType.ENTERTAINMENT


class NoExpenseOver250(PerExpenseRule):
    @property
    def name(self) -> str:
        return "NoExpenseOver250"

    def evaluate(self, expense: Expense) -> bool:
        return expense.amount_usd <= Decimal("250")

class NoExpenseOver300(PerExpenseRule):
    @property
    def name(self) -> str:
        return "NoExpenseOver250"

    def evaluate(self, expense: Expense) -> bool:
        return expense.amount_usd <= Decimal("300")