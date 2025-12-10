from src.expense import Expense
from datetime import date

def test_expense_creation_and_csv_row():
    e = Expense(123.45, "Food", "2024-05-10", "Dinner")
    assert e.amount == 123.45
    assert e.category == "Food"
    assert e.date == date(2024, 5, 10)
    row = e.to_csv_row()
    assert row[0] == "2024-05-10"
    assert row[1] == "Food"
    assert float(row[2]) == 123.45
