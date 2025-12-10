"""Entry point for Personal Finance Manager CLI."""
from src.menu import main_menu
from src.file_manager import ensure_data_files_exist

def main():
    ensure_data_files_exist()
    print("="*42)
    print("     PERSONAL FINANCE MANAGER - CLI")
    print("="*42)
    main_menu()

if __name__ == "__main__":
    main()
