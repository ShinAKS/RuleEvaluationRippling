"""
We plan to offer a corporate credit card to companies that employees can use for business expenses.
Managers can set policies on the cards so that employees do not misuse the card or exceed allowances.
We're going to be building the rules engine that supports this product.
You are encouraged to ask product-oriented questions and to share your assumptions.

We will start with some very basic rules:

* No expense at a restaurant can exceed $75 ("vendor_type" == "restaurant")
* No airfare expenses ("expense_type" == "airfare")
* No entertainment expenses ("expense_type" == "entertainment")
* No expenses over $250
* A trip cannot exceed $2000 in total expenses
* Total meal expenses cannot exceed $200 per trip

Let's look at an example of an expense:
"""

(
    {"expense_id": "001", "trip_id": "001", "amount_usd": "49.99", "expense_type": "client_hosting", "vendor_type": "restaurant", "vendor_name": "Outback Roadhouse"},
)
"""
Let's design a system that can handle these rules and flag expenses and trips that violate them.
Implement the following function:

```
evaluate_rules(rules: list<rule>, expenses: list<expense>) -> ???
```

Expenses will be provided to you as a list of hashmap/dictionary objects with `string` keys and values.

The return type of evaluate_rules is up to you.

In the future, we will add more types of rules and allow rule creation via an API, so we encourage you to think about the flexibility of your design.

Before you get started coding, let's discuss the return function's return type.
"""