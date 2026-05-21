from dataclasses import dataclass
from decimal import Decimal

from .enums import ExpenseType, VendorType


@dataclass(frozen=True)
class Expense:
    expense_id: str
    trip_id: str
    amount_usd: Decimal
    expense_type: ExpenseType
    vendor_type: VendorType
    vendor_name: str

    @classmethod
    def from_dict(cls, data: dict) -> "Expense":
        return cls(
            expense_id=data["expense_id"],
            trip_id=data["trip_id"],
            amount_usd=Decimal(str(data["amount_usd"])),
            expense_type=ExpenseType(data["expense_type"]),
            vendor_type=VendorType(data["vendor_type"]),
            vendor_name=data["vendor_name"],
        )
