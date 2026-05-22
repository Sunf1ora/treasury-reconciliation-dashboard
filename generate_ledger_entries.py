import pandas as pd
import numpy as np
from pathlib import Path

# ------------------------------------------------------------
# Project 1 Day 4
# Generate simulated ledger entries based on bank statement transactions
# All data is fictional and does not contain real government, bank, or account information.
# ------------------------------------------------------------

np.random.seed(43)

# Set project paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

# Read transaction data from Day 3
transactions_path = DATA_DIR / "transactions.csv"
transactions = pd.read_csv(transactions_path)

# Convert date column to datetime
transactions["date"] = pd.to_datetime(transactions["date"])

# Map transaction types to ledger categories
ledger_category_map = {
    "budget_execution_payment": "Budget Expenditure",
    "non_tax_revenue_collection": "Non-tax Revenue",
    "off_budget_fund_transfer": "Off-budget Fund Transfer",
    "project_fund_payment": "Project Fund Expenditure",
    "refund": "Refund and Reversal",
    "temporary_holding": "Temporary Holding",
    "inter_fund_transfer": "Inter-fund Transfer",
    "audit_adjustment": "Audit Adjustment",
    "year_end_settlement": "Year-end Settlement"
}

# Map inflow/outflow to debit/credit logic for this simulated project
# This is simplified and designed for reconciliation practice, not formal accounting instruction.
def assign_debit_credit(direction, amount):
    if direction == "inflow":
        debit_amount = amount
        credit_amount = 0
    else:
        debit_amount = 0
        credit_amount = amount
    return debit_amount, credit_amount

ledger_records = []

for index, row in transactions.iterrows():
    debit_amount, credit_amount = assign_debit_credit(row["direction"], row["amount"])

    # Most ledger entries are posted on the same day or within 1-3 days
    posting_delay_days = np.random.choice([0, 1, 2, 3], p=[0.55, 0.25, 0.15, 0.05])
    posting_date = row["date"] + pd.Timedelta(days=int(posting_delay_days))

    # Most entries are posted and reviewed
    posted_status = np.random.choice(["posted", "pending"], p=[0.94, 0.06])
    review_status = np.random.choice(["reviewed", "not_reviewed"], p=[0.88, 0.12])

    ledger_record = {
        "ledger_id": f"L{index + 1:06d}",
        "transaction_id": row["transaction_id"],
        "ledger_date": posting_date.strftime("%Y-%m-%d"),
        "transaction_date": row["date"].strftime("%Y-%m-%d"),
        "month": row["month"],
        "account_id": row["account_id"],
        "account_name": row["account_name"],
        "department": row["department"],
        "voucher_id": row["voucher_id"],
        "ledger_category": ledger_category_map.get(row["transaction_type"], "Other"),
        "transaction_type": row["transaction_type"],
        "direction": row["direction"],
        "ledger_amount": row["amount"],
        "debit_amount": debit_amount,
        "credit_amount": credit_amount,
        "posted_status": posted_status,
        "review_status": review_status,
        "data_source": "ledger_system"
    }

    ledger_records.append(ledger_record)

ledger_entries = pd.DataFrame(ledger_records)

# Sort ledger entries by ledger date and ledger ID
ledger_entries = ledger_entries.sort_values(by=["ledger_date", "ledger_id"]).reset_index(drop=True)

# Export to CSV
output_path = DATA_DIR / "ledger_entries.csv"
ledger_entries.to_csv(output_path, index=False, encoding="utf-8-sig")

print("ledger_entries.csv has been created successfully.")
print(f"File saved to: {output_path}")
print()
print("Number of ledger entries:", len(ledger_entries))
print()
print("Preview:")
print(ledger_entries.head(10))

print()
print("Ledger category summary:")
print(
    ledger_entries
    .groupby(["ledger_category", "direction"])["ledger_amount"]
    .agg(["count", "sum"])
    .reset_index()
)

print()
print("Posted status summary:")
print(ledger_entries["posted_status"].value_counts())

print()
print("Review status summary:")
print(ledger_entries["review_status"].value_counts())