import pandas as pd
import sqlite3
from pathlib import Path

# ------------------------------------------------------------
# Project 1 Day 6
# Load CSV datasets into a SQLite database for reconciliation SQL checks
# All data is fictional and used for portfolio practice only.
# ------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

db_path = DATA_DIR / "treasury_reconciliation.db"

# CSV file paths
bank_accounts_path = DATA_DIR / "bank_accounts.csv"
transactions_path = DATA_DIR / "transactions.csv"
ledger_with_exceptions_path = DATA_DIR / "ledger_entries_with_exceptions.csv"
manual_exception_log_path = DATA_DIR / "manual_exception_log.csv"

# Read CSV files
bank_accounts = pd.read_csv(bank_accounts_path)
transactions = pd.read_csv(transactions_path)
ledger_entries = pd.read_csv(ledger_with_exceptions_path)
manual_exception_log = pd.read_csv(manual_exception_log_path)

# Create SQLite connection
conn = sqlite3.connect(db_path)

# Load DataFrames into SQLite tables
bank_accounts.to_sql("bank_accounts", conn, if_exists="replace", index=False)
transactions.to_sql("transactions", conn, if_exists="replace", index=False)
ledger_entries.to_sql("ledger_entries", conn, if_exists="replace", index=False)
manual_exception_log.to_sql("manual_exception_log", conn, if_exists="replace", index=False)

# Quick table count checks
tables = ["bank_accounts", "transactions", "ledger_entries", "manual_exception_log"]

print("SQLite database created successfully.")
print(f"Database saved to: {db_path}")
print()

for table in tables:
    count_query = f"SELECT COUNT(*) AS row_count FROM {table};"
    row_count = pd.read_sql_query(count_query, conn).iloc[0, 0]
    print(f"{table}: {row_count} rows")

conn.close()