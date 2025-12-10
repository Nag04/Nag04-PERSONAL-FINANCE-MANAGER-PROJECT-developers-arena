"""CSV read/write operations, backup & restore
"""
import csv
import os
from datetime import datetime
from shutil import copy2, make_archive
from src.expense import Expense

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
DATA_FILE = os.path.join(DATA_DIR, "expenses.csv")
BACKUP_DIR = os.path.join(DATA_DIR, "backups")

CSV_HEADER = ["Date", "Category", "Amount", "Description"]

def ensure_data_files_exist():
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(BACKUP_DIR, exist_ok=True)
    if not os.path.exists(DATA_FILE):
        # create with header
        with open(DATA_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(CSV_HEADER)

def load_expenses():
    expenses = []
    if not os.path.exists(DATA_FILE):
        return expenses
    with open(DATA_FILE, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader, None)
        for row in reader:
            if len(row) < 4:
                continue
            try:
                exp = Expense.from_csv_row(row)
                expenses.append(exp)
            except Exception:
                # skip malformed row
                continue
    return expenses

def save_expenses(expenses):
    with open(DATA_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(CSV_HEADER)
        for e in expenses:
            writer.writerow(e.to_csv_row())

def append_expense(expense):
    # Add a single expense to file
    with open(DATA_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(expense.to_csv_row())

def backup_data():
    """Create a timestamped copy of the CSV file and a zip archive of the data folder."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = os.path.join(BACKUP_DIR, f"expenses_backup_{timestamp}.csv")
    copy2(DATA_FILE, backup_name)
    # also create a zip archive of data folder for convenience
    archive_name = os.path.join(BACKUP_DIR, f"data_archive_{timestamp}")
    make_archive(archive_name, 'zip', os.path.abspath(os.path.join(DATA_DIR)))
    return backup_name, archive_name + ".zip"

def restore_data(backup_csv_path):
    if not os.path.exists(backup_csv_path):
        raise FileNotFoundError("Backup file does not exist.")
    copy2(backup_csv_path, DATA_FILE)
