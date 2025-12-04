# db.py
import mysql.connector
from config import DB_CONFIG

def get_connection():
    return mysql.connector.connect(**DB_CONFIG)

def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS categories (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) UNIQUE NOT NULL
        );
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INT AUTO_INCREMENT PRIMARY KEY,
            amount DECIMAL(10,2) NOT NULL,
            date DATE NOT NULL,
            description VARCHAR(255),
            category_id INT NOT NULL,
            FOREIGN KEY (category_id) REFERENCES categories(id)
        );
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS budgets (
            id INT AUTO_INCREMENT PRIMARY KEY,
            category_id INT NOT NULL,
            year INT NOT NULL,
            month INT NOT NULL,
            amount DECIMAL(10,2) NOT NULL,
            alert_threshold DECIMAL(5,2),
            UNIQUE(category_id, year, month),
            FOREIGN KEY (category_id) REFERENCES categories(id)
        );
    """)

    conn.commit()
    conn.close()

def seed_default_categories():
    conn = get_connection()
    cur = conn.cursor()

    defaults = ["Food", "Transport", "Entertainment", "Bills", "Groceries"]

    for name in defaults:
        cur.execute("INSERT IGNORE INTO categories(name) VALUES(%s)", (name,))

    conn.commit()
    conn.close()
