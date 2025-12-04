# models.py
from db import get_connection
from datetime import date
from decimal import Decimal

def get_category_id(name):
    conn = get_connection()
    cur = conn.cursor()

    name = name.strip().title()

    cur.execute("SELECT id FROM categories WHERE name=%s", (name,))
    row = cur.fetchone()

    if row:
        conn.close()
        return row[0]

    cur.execute("INSERT INTO categories(name) VALUES(%s)", (name,))
    conn.commit()
    cid = cur.lastrowid
    conn.close()
    return cid


def add_expense(amount, category, expense_date=None, description=""):
    if expense_date is None:
        expense_date = date.today()

    category_id = get_category_id(category)

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO expenses(amount, date, description, category_id)
        VALUES (%s, %s, %s, %s)
    """, (amount, expense_date, description, category_id))

    conn.commit()
    conn.close()

    return check_budget_alerts(category_id, expense_date.year, expense_date.month)


def set_budget(category, year, month, amount, threshold=None):
    category_id = get_category_id(category)

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO budgets(category_id, year, month, amount, alert_threshold)
        VALUES (%s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE amount=%s, alert_threshold=%s
    """, (category_id, year, month, amount, threshold, amount, threshold))

    conn.commit()
    conn.close()


def total_spent(category_id, year, month):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT COALESCE(SUM(amount), 0)
        FROM expenses
        WHERE category_id=%s AND YEAR(date)=%s AND MONTH(date)=%s
    """, (category_id, year, month))

    spent = Decimal(cur.fetchone()[0])
    conn.close()
    return spent


def get_budget(category_id, year, month):
    conn = get_connection()
    cur = conn.cursor()

    # exact month budget
    cur.execute("""
        SELECT amount, alert_threshold
        FROM budgets
        WHERE category_id=%s AND year=%s AND month=%s
    """, (category_id, year, month))

    row = cur.fetchone()

    # fallback month = 0
    if not row:
        cur.execute("""
            SELECT amount, alert_threshold
            FROM budgets
            WHERE category_id=%s AND year=%s AND month=0
        """, (category_id, year))
        row = cur.fetchone()

    conn.close()
    return row


def check_budget_alerts(category_id, year, month):
    budget = get_budget(category_id, year, month)
    alerts = []

    if not budget:
        return alerts

    amount, threshold = budget
    spent = total_spent(category_id, year, month)

    if spent > amount:
        alerts.append(f"[!] Budget exceeded: spent {spent} > {amount}")

    if threshold is not None:
        remaining = amount - spent
        if remaining <= amount * Decimal(threshold):
            alerts.append(f"[!] Warning: only {remaining} left")

    return alerts


def get_monthly_total(year, month):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT COALESCE(SUM(amount), 0)
        FROM expenses
        WHERE YEAR(date)=%s AND MONTH(date)=%s
    """, (year, month))

    total = cur.fetchone()[0]
    conn.close()
    return total


def get_category_report(year, month):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT id, name FROM categories")
    categories = cur.fetchall()

    report = []

    for cid, name in categories:
        spent = float(total_spent(cid, year, month))
        budget = get_budget(cid, year, month)

        if budget:
            amount, _ = budget
            remaining = float(amount) - spent
        else:
            amount = None
            remaining = None

        report.append({
            "category": name,
            "spent": spent,
            "budget": float(amount) if amount else None,
            "remaining": remaining
        })

    conn.close()
    return report
