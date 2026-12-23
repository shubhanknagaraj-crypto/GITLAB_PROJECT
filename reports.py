"""Part 2: Viewing expenses and category-wise summaries."""


def view_expenses(expenses):
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    print("\n--- All Expenses ---")
    print(f"{'ID':<4} {'Date':<12} {'Category':<16} {'Amount (₹)':>12}  Note")
    print("-" * 60)
    total = 0.0
    for exp in expenses:
        total += exp["amount"]
        print(
            f"{exp['id']:<4} {exp['date']:<12} {exp['category']:<16} "
            f"{exp['amount']:>12.2f}  {exp['note']}"
        )
    print("-" * 60)
    print(f"{'Total':<34} {total:>12.2f}")


def category_summary(expenses):
    if not expenses:
        print("\nNo expenses to summarize yet.")
        return

    totals = {}
    grand_total = 0.0
    for exp in expenses:
        cat = exp["category"]
        totals[cat] = totals.get(cat, 0.0) + exp["amount"]
        grand_total += exp["amount"]

    print("\n--- Summary by Category ---")
    for cat, amt in sorted(totals.items(), key=lambda item: item[1], reverse=True):
        pct = (amt / grand_total) * 100
        print(f"  {cat:<16} ₹{amt:>10.2f}  ({pct:5.1f}%)")
    print("-" * 40)
    print(f"  {'Total':<16} ₹{grand_total:>10.2f}")
