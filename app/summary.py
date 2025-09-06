# app/summary.py
from collections import defaultdict

# --- Map ML categories to main budget categories ---
CATEGORY_MAP = {
    "Dining": "wants",
    "Education": "needs",
    "Entertainment": "wants",
    "Groceries": "needs",
    "Health": "needs",
    "Income:Other": "savings",
    "Income:Salary": "savings",
    "Rent": "needs",
    "Shopping": "wants",
    "Transfer": "needs",
    "Transport": "needs",
    "Travel": "wants",
    "Utilities": "needs"
}

def summarize_transactions(transactions, budget):
    """
    transactions: list of Transaction objects
    budget: Budget object
    Returns a dict containing:
        - budget
        - spending (mapped to needs/wants/savings)
        - spending_ml (raw ML categories)
        - alerts
    """
    spending_ml = defaultdict(float)
    spending_main = {"needs": 0, "wants": 0, "savings": 0}

    for t in transactions:
        spending_ml[t.category] += float(t.amount)
        main_cat = CATEGORY_MAP.get(t.category, "wants")  # default "wants"
        spending_main[main_cat] += float(t.amount)

    # Check for budget limits and create alerts
    alerts = []
    for cat in ["needs", "wants", "savings"]:
        if spending_main[cat] > float(getattr(budget, cat)):
            alerts.append(f"{cat.capitalize()} budget exceeded!")

    return {
        "budget": {
            "needs": float(budget.needs),
            "wants": float(budget.wants),
            "savings": float(budget.savings)
        },
        "spending": spending_main,
        "spending_ml": dict(spending_ml),  # raw 13 categories
        "alerts": alerts
    }
