"""Expense class and simple helpers
"""
from datetime import datetime

class Expense:
    def __init__(self, amount, category, date, description=""):
        # amount may be a str or number
        self.amount = float(amount)
        self.category = str(category).strip()
        # date is expected to be a datetime.date or 'YYYY-MM-DD' string
        if isinstance(date, str):
            self.date = datetime.strptime(date, "%Y-%m-%d").date()
        else:
            self.date = date
        self.description = str(description).strip()

    def to_csv_row(self):
        return [self.date.strftime("%Y-%m-%d"), self.category, f"{self.amount:.2f}", self.description]

    @classmethod
    def from_csv_row(cls, row):
        # row expected: [Date, Category, Amount, Description]
        date, category, amount, description = row
        return cls(float(amount), category, date, description)

    def __str__(self):
        return f"{self.date} | {self.category}: ₹{self.amount:.2f} - {self.description}"
