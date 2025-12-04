# app.py
from db import init_db, seed_default_categories
from models import (
    add_expense,
    set_budget,
    get_monthly_total,
    get_category_report
)
from datetime import datetime

def main_menu():
    while True:
        print("\n==== Expense Tracker ====")
        print("1. Add Expense")
        print("2. Set Budget")
        print("3. Monthly Total Report")
        print("4. Spending vs Budget Report")
        print("5. Exit")

        choice = input("Choose: ")

        if choice == "1":
            add_expense_menu()
        elif choice == "2":
            set_budget_menu()
        elif choice == "3":
            month_total_menu()
        elif choice == "4":
            category_report_menu()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option")


def add_expense_menu():
    amt = float(input("Amount: "))
    cat = input("Category: ")
    date_str = input("Date (YYYY-MM-DD or leave blank): ")

    date_val = (
        datetime.strptime(date_str, "%Y-%m-%d").date()
        if date_str.strip()
        else None
    )

    desc = input("Description: ")

    alerts = add_expense(amt, cat, date_val, desc)
    print("Expense added!")

    for a in alerts:
        print(a)


def set_budget_menu():
    cat = input("Category: ")
    year = int(input("Year: "))
    month = int(input("Month (1-12, or 0 for default): "))
    amt = float(input("Budget Amount: "))
    threshold = input("Alert threshold (0.1 for 10%, blank for none): ")

    threshold = float(threshold) if threshold.strip() else None

    set_budget(cat, year, month, amt, threshold)
    print("Budget saved.")


def month_total_menu():
    year = int(input("Year: "))
    month = int(input("Month: "))

    total = get_monthly_total(year, month)
    print(f"Total spending = {total}")


def category_report_menu():
    year = int(input("Year: "))
    month = int(input("Month: "))

    report = get_category_report(year, month)

    print("\n-- Spending vs Budget --")
    for r in report:
        print(f"{r['category']} → spent: {r['spent']} | budget: {r['budget']} | remaining: {r['remaining']}")


if __name__ == "__main__":
    print("Setting up database...")
    init_db()
    seed_default_categories()
    main_menu()
