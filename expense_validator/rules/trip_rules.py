from decimal import Decimal

from ..models.enums import VendorType
from ..models.expense import Expense
from .base import TripRule


class TripTotalUnder2000(TripRule):
    @property
    def name(self) -> str:
        return "TripTotalUnder2000"

    def evaluate(self, expenses: list[Expense]) -> set[str]:
        total = sum(e.amount_usd for e in expenses)
        if total > Decimal("2000"):
            return {e.expense_id for e in expenses}
        return set()


class TripMealsUnder200(TripRule):
    @property
    def name(self) -> str:
        return "TripMealsUnder200"

    def evaluate(self, expenses: list[Expense]) -> set[str]:
        meal_expenses = [e for e in expenses if e.vendor_type == VendorType.RESTAURANT]
        total = sum(e.amount_usd for e in meal_expenses)
        if total > Decimal("200"):
            return {e.expense_id for e in meal_expenses}
        return set()
