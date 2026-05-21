from pathlib import Path

from expense_validator import Expense, RuleEngine
from expense_validator.rules.loader import load_rules

RAW_EXPENSES = [
    # trip 001 — restaurant under limit (valid)
    {"expense_id": "001", "trip_id": "001", "amount_usd": "49.99", "expense_type": "client_hosting", "vendor_type": "restaurant", "vendor_name": "Outback Roadhouse"},
    # trip 001 — restaurant over $75 limit
    {"expense_id": "002", "trip_id": "001", "amount_usd": "80.00", "expense_type": "client_hosting", "vendor_type": "restaurant", "vendor_name": "Fancy Steakhouse"},
    # trip 001 — airfare (blocked) and over $250
    {"expense_id": "003", "trip_id": "001", "amount_usd": "300.00", "expense_type": "airfare", "vendor_type": "airline", "vendor_name": "Delta"},
    # trip 002 — entertainment (blocked)
    {"expense_id": "004", "trip_id": "002", "amount_usd": "100.00", "expense_type": "entertainment", "vendor_type": "theater", "vendor_name": "Broadway"},
    # trip 003 — meals exceed $200 trip limit (both flagged)
    {"expense_id": "005", "trip_id": "003", "amount_usd": "120.00", "expense_type": "meals", "vendor_type": "restaurant", "vendor_name": "The Grill"},
    {"expense_id": "006", "trip_id": "003", "amount_usd": "100.00", "expense_type": "meals", "vendor_type": "restaurant", "vendor_name": "Pasta Palace"},
    # trip 004 — trip total exceeds $2000 (all flagged)
    {"expense_id": "007", "trip_id": "004", "amount_usd": "1200.00", "expense_type": "travel", "vendor_type": "hotel", "vendor_name": "Marriott"},
    {"expense_id": "008", "trip_id": "004", "amount_usd": "900.00", "expense_type": "client_hosting", "vendor_type": "restaurant", "vendor_name": "Ruth's Chris"},
]

per_expense_rules, trip_rules = load_rules(Path(__file__).parent / "rules.yaml")

engine = RuleEngine(per_expense_rules=per_expense_rules, trip_rules=trip_rules)

expenses = [Expense.from_dict(e) for e in RAW_EXPENSES]
results = engine.evaluate(expenses)

print(f"{'ID':<6} {'Status':<10} Failed Rules")
print("-" * 60)
for r in results:
    rules_str = ", ".join(r.failed_rules) if r.failed_rules else "-"
    print(f"{r.expense_id:<6} {r.status.value:<10} {rules_str}")
