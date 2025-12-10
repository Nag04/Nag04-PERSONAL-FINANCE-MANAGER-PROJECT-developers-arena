"""Interactive command-line menu
"""
import os
from src.file_manager import load_expenses, append_expense, save_expenses, backup_data, restore_data
from src.expense import Expense
from src.utils import validate_amount, parse_date, validate_category, format_currency
from src.reports import pretty_print_summary, monthly_report
from datetime import datetime

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def pause():
    input("Press Enter to continue...")

def add_new_expense():
    print("\nADD NEW EXPENSE:")
    try:
        amt_str = input("Enter amount: ").strip()
        amount = validate_amount(amt_str)
        category = input("Enter category (Food/Transport/Entertainment/Shopping/Bills/Salary/Other or custom): ").strip()
        category = validate_category(category) if category else "Other"
        date_str = input("Enter date (YYYY-MM-DD) [leave blank for today]: ").strip()
        if not date_str:
            date_obj = datetime.today().date()
        else:
            date_obj = parse_date(date_str)
        description = input("Enter description: ").strip()
    except Exception as e:
        print(f"Error: {e}")
        return

    expense = Expense(amount, category, date_obj, description)
    try:
        append_expense(expense)
        print("\n✅ Expense added successfully!")
    except Exception as e:
        print(f"Failed to save expense: {e}")

def view_all_expenses():
    print("\nALL EXPENSES:")
    expenses = load_expenses()
    if not expenses:
        print("No expenses recorded.")
        return
    for i, e in enumerate(expenses, 1):
        print(f"{i}. {e}")

def view_category_summary():
    expenses = load_expenses()
    if not expenses:
        print("No data.")
        return
    pretty_print_summary(expenses)

def generate_monthly_report():
    try:
        year = int(input("Enter year (YYYY): ").strip())
        month = int(input("Enter month (1-12): ").strip())
        if month < 1 or month > 12:
            raise ValueError("Month must be 1-12.")
    except Exception as e:
        print(f"Invalid input: {e}")
        return
    expenses = load_expenses()
    report = monthly_report(expenses, year, month)
    print("\nMONTHLY REPORT")
    print(f"Period: {year}-{month:02d}")
    print(f"Entries: {report['count']}")
    print(f"Total: {format_currency(report['total'])}")
    print(f"Average per entry: {format_currency(report['average'])}")
    print("Category breakdown:")
    for c in report['category_summary']:
        print(f" - {c['category']}: {format_currency(c['total'])} (count {c['count']})")

def search_expenses():
    q = input("Search by description text or category (case-insensitive): ").strip().lower()
    if not q:
        print("No query entered.")
        return
    expenses = load_expenses()
    results = [e for e in expenses if q in e.description.lower() or q in e.category.lower()]
    print(f"\nFound {len(results)} result(s):")
    for r in results:
        print(" -", r)

def backup_menu():
    print("Creating backup...")
    try:
        csv_path, archive_path = backup_data()
        print(f"Backup CSV: {csv_path}")
        print(f"Backup archive: {archive_path}")
    except Exception as e:
        print(f"Backup failed: {e}")

def restore_menu():
    backups = os.listdir(os.path.join(os.path.dirname(__file__), "..", "data", "backups"))
    backups = [b for b in backups if b.endswith(".csv")]
    if not backups:
        print("No CSV backups found.")
        return
    print("Available CSV backups:")
    for i, b in enumerate(backups, 1):
        print(f"{i}. {b}")
    try:
        choice = int(input("Enter number to restore (0 to cancel): ").strip())
        if choice == 0:
            return
        selected = backups[choice-1]
        backup_path = os.path.join(os.path.dirname(__file__), "..", "data", "backups", selected)
        restore_data(backup_path)
        print("Restore complete.")
    except Exception as e:
        print(f"Restore failed: {e}")

def export_report_csv():
    # Export a simple category summary CSV for all data
    from src.reports import category_summary
    import csv
    expenses = load_expenses()
    if not expenses:
        print("No data to export.")
        return
    summary = category_summary(expenses)
    path = os.path.join(os.path.dirname(__file__), "..", "data", f"category_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv")
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Category", "Total", "Count", "Average"])
        for c in summary:
            writer.writerow([c["category"], f"{c['total']:.2f}", c["count"], f"{c['average']:.2f}"])
    print(f"Exported category report to {path}")

def main_menu():
    while True:
        print("\nMAIN MENU:")
        print("1. Add New Expense")
        print("2. View All Expenses")
        print("3. View Category-wise Summary")
        print("4. Generate Monthly Report")
        print("5. Search Expenses")
        print("6. Backup Data")
        print("7. Restore Data")
        print("8. Export Category Report (CSV)")
        print("9. Exit")
        choice = input("Enter your choice (1-9): ").strip()
        if choice == "1":
            add_new_expense()
            pause()
        elif choice == "2":
            view_all_expenses()
            pause()
        elif choice == "3":
            view_category_summary()
            pause()
        elif choice == "4":
            generate_monthly_report()
            pause()
        elif choice == "5":
            search_expenses()
            pause()
        elif choice == "6":
            backup_menu()
            pause()
        elif choice == "7":
            restore_menu()
            pause()
        elif choice == "8":
            export_report_csv()
            pause()
        elif choice == "9":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please choose 1-9.")
            pause()
