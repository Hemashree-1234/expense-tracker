import os

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "mysql"),
    "user": os.getenv("DB_USER", "expense_user"),
    "password": os.getenv("DB_PASSWORD", "expense123"),
    "database": os.getenv("DB_NAME", "expense_tracker")
}
