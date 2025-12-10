"""Report generation functions:
- total expenses
- average expense
- category-wise summary
- monthly report
"""
from collections import defaultdict
from datetime import date
from src.file_manager import load_expenses
from src.utils import format_currency

def total_and_average(expenses):
    total = sum(e.amount for e in expenses)
    avg = total / len(expenses) if expenses else 0.0
    return total, avg

def category_summary(expenses):
    by_cat = defaultdict(float)
    counts = defaultdict(int)
    for e in expenses:
        by_cat[e.category] += e.amount
        counts[e.category] += 1
    summary = []
    for cat, amt in by_cat.items():
        summary.append({
            "category": cat,
            "total": amt,
            "count": counts[cat],
            "average": amt / counts[cat] if counts[cat] else 0.0
        })
    return summary

def monthly_report(expenses, year, month):
    # filter by month
    filtered = [e for e in expenses if e.date.year == year and e.date.month == month]
    total, avg = total_and_average(filtered)
    cat = category_summary(filtered)
    return {
        "year": year,
        "month": month,
        "count": len(filtered),
        "total": total,
        "average": avg,
        "category_summary": cat
    }

def pretty_print_summary(expenses):
    total, avg = total_and_average(expenses)
    print("="*40)
    print("SUMMARY")
    print(f"Total expenses: {format_currency(total)}")
    print(f"Average per entry: {format_currency(avg)}")
    print(f"Number of entries: {len(expenses)}")
    print("-"*40)
    print("Category-wise totals:")
    for c in category_summary(expenses):
        print(f" - {c['category']}: {format_currency(c['total'])} (count: {c['count']}, avg: {format_currency(c['average'])})")
    print("="*40)
