from dataclasses import dataclass, field
from enum import Enum


class ExpenseStatus(str, Enum):
    VALID = "Valid"
    INVALID = "Invalid"


@dataclass
class ValidationResult:
    expense_id: str
    status: ExpenseStatus
    failed_rules: list[str] = field(default_factory=list)

    def __repr__(self) -> str:
        if self.status == ExpenseStatus.VALID:
            return f"ValidationResult(expense_id={self.expense_id!r}, status=Valid)"
        return (
            f"ValidationResult(expense_id={self.expense_id!r}, status=Invalid, "
            f"failed_rules={self.failed_rules})"
        )
