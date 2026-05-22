import pandas as pd
import sqlite3
from pathlib import Path

# ------------------------------------------------------------
# Project 1 Day 6
# Run SQL reconciliation checks and export exception result tables
# ------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

db_path = DATA_DIR / "treasury_reconciliation.db"

conn = sqlite3.connect(db_path)

sql_checks = {
    "missing_in_ledger": """
        SELECT
            t.transaction_id,
            t.date,
            t.account_id,
            t.account_name,
            t.department,
            t.transaction_type,
            t.direction,
            t.amount,
            t.voucher_id
        FROM transactions t
        LEFT JOIN ledger_entries l
            ON t.transaction_id = l.transaction_id
        WHERE l.transaction_id IS NULL;
    """,

    "extra_ledger_entries": """
        SELECT
            l.ledger_id,
            l.transaction_id,
            l.ledger_date,
            l.account_id,
            l.account_name,
            l.department,
            l.ledger_category,
            l.direction,
            l.ledger_amount,
            l.voucher_id,
            l.posted_status,
            l.review_status
        FROM ledger_entries l
        LEFT JOIN transactions t
            ON l.transaction_id = t.transaction_id
        WHERE t.transaction_id IS NULL;
    """,

    "amount_mismatches": """
        SELECT
            t.transaction_id,
            t.date AS bank_transaction_date,
            l.ledger_date,
            t.account_id,
            t.account_name,
            t.department,
            t.transaction_type,
            t.direction,
            t.amount AS bank_amount,
            l.ledger_amount,
            l.ledger_amount - t.amount AS amount_difference,
            t.voucher_id AS bank_voucher_id,
            l.voucher_id AS ledger_voucher_id,
            l.ledger_id
        FROM transactions t
        INNER JOIN ledger_entries l
            ON t.transaction_id = l.transaction_id
        WHERE t.amount <> l.ledger_amount;
    """,

    "missing_vouchers": """
        SELECT
            l.ledger_id,
            l.transaction_id,
            l.ledger_date,
            l.account_id,
            l.account_name,
            l.department,
            l.ledger_category,
            l.direction,
            l.ledger_amount,
            l.voucher_id,
            l.posted_status,
            l.review_status
        FROM ledger_entries l
        WHERE l.voucher_id IS NULL
           OR TRIM(l.voucher_id) = '';
    """,

    "duplicate_ledger_entries": """
        SELECT
            l.transaction_id,
            COUNT(*) AS ledger_entry_count,
            SUM(l.ledger_amount) AS total_ledger_amount,
            GROUP_CONCAT(l.ledger_id, ', ') AS ledger_ids
        FROM ledger_entries l
        GROUP BY l.transaction_id
        HAVING COUNT(*) > 1;
    """,

    "review_exceptions": """
        SELECT
            l.ledger_id,
            l.transaction_id,
            l.ledger_date,
            l.account_id,
            l.account_name,
            l.department,
            l.ledger_category,
            l.direction,
            l.ledger_amount,
            l.voucher_id,
            l.posted_status,
            l.review_status
        FROM ledger_entries l
        WHERE l.posted_status = 'pending'
           OR l.review_status <> 'reviewed';
    """
}

summary_rows = []

for check_name, query in sql_checks.items():
    result = pd.read_sql_query(query, conn)

    output_path = DATA_DIR / f"sql_{check_name}.csv"
    result.to_csv(output_path, index=False, encoding="utf-8-sig")

    summary_rows.append({
        "check_name": check_name,
        "exception_count": len(result),
        "output_file": f"data/sql_{check_name}.csv"
    })

    print(f"{check_name}: {len(result)} exceptions found")
    print(f"Saved to: {output_path}")
    print()

summary = pd.DataFrame(summary_rows)
summary_path = DATA_DIR / "sql_reconciliation_summary.csv"
summary.to_csv(summary_path, index=False, encoding="utf-8-sig")

print("SQL reconciliation checks completed.")
print(f"Summary saved to: {summary_path}")
print()
print(summary)

conn.close()