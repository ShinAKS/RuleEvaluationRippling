from abc import ABC, abstractmethod

from ..models.expense import Expense


class PerExpenseRule(ABC):
    """Evaluated independently for each expense."""

    @property
    @abstractmethod
    def name(self) -> str: ...

    @abstractmethod
    def evaluate(self, expense: Expense) -> bool:
        """Return True if the expense passes this rule."""
        ...


class TripRule(ABC):
    """Evaluated against all expenses belonging to a single trip."""

    @property
    @abstractmethod
    def name(self) -> str: ...

    @abstractmethod
    def evaluate(self, expenses: list[Expense]) -> set[str]:
        """Return the set of expense_ids that violate this rule."""
        ...
