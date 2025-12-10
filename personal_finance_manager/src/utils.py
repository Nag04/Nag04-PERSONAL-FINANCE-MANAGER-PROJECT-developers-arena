"""Utility functions: validation, formatting
"""
from datetime import datetime

VALID_CATEGORIES = ["Food", "Transport", "Entertainment", "Shopping", "Bills", "Salary", "Other"]

def parse_date(date_str):
    """
    Parse date string in YYYY-MM-DD format. Raise ValueError on failure.
    """
    return datetime.strptime(date_str, "%Y-%m-%d").date()

def validate_amount(amount_str):
    """
    Validate amount string, return float if valid.
    """
    try:
        value = float(amount_str)
        if value < 0:
            raise ValueError("Amount must be non-negative.")
        return value
    except ValueError:
        raise ValueError("Invalid amount. Please enter a number (e.g., 1500 or 12.50).")

def validate_category(cat):
    cat_clean = cat.strip().title()
    if cat_clean not in VALID_CATEGORIES:
        # allow custom categories, but warn
        return cat_clean
    return cat_clean

def format_currency(amount):
    # simple formatting; symbol ₹ used per brief
    return f"₹{amount:,.2f}"
