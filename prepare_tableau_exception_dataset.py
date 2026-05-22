import pandas as pd
from pathlib import Path

# ------------------------------------------------------------
# Project 1 Day 7
# Prepare Tableau-ready reconciliation exception datasets
# ------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

# Input files from Day 6
files = {
    "missing_in_ledger": DATA_DIR / "sql_missing_in_ledger.csv",
    "extra_ledger_entries": DATA_DIR / "sql_extra_ledger_entries.csv",
    "amount_mismatches": DATA_DIR / "sql_amount_mismatches.csv",
    "missing_vouchers": DATA_DIR / "sql_missing_vouchers.csv",
    "duplicate_ledger_entries": DATA_DIR / "sql_duplicate_ledger_entries.csv",
    "review_exceptions": DATA_DIR / "sql_review_exceptions.csv",
}

standard_columns = [
    "exception_type",
    "transaction_id",
    "ledger_id",
    "date",
    "ledger_date",
    "account_id",
    "account_name",
    "department",
    "transaction_type",
    "ledger_category",
    "direction",
    "bank_amount",
    "ledger_amount",
    "amount_difference",
    "voucher_id",
    "posted_status",
    "review_status",
    "exception_priority",
    "recommended_action",
    "source_file"
]

def add_missing_columns(df):
    for col in standard_columns:
        if col not in df.columns:
            df[col] = None
    return df[standard_columns]

all_exception_tables = []

# 1. Missing in ledger
df = pd.read_csv(files["missing_in_ledger"])
df["exception_type"] = "Missing in ledger"
df["ledger_id"] = None
df["ledger_date"] = None
df["bank_amount"] = df["amount"]
df["ledger_amount"] = None
df["amount_difference"] = None
df["posted_status"] = None
df["review_status"] = None
df["exception_priority"] = "High"
df["recommended_action"] = "Create or investigate missing ledger entry"
df["source_file"] = files["missing_in_ledger"].name
all_exception_tables.append(add_missing_columns(df))

# 2. Extra ledger entries
df = pd.read_csv(files["extra_ledger_entries"])
df["exception_type"] = "Extra ledger entry"
df["date"] = None
df["bank_amount"] = None
df["amount_difference"] = None
df["exception_priority"] = "High"
df["recommended_action"] = "Verify whether ledger entry has valid bank transaction support"
df["source_file"] = files["extra_ledger_entries"].name
all_exception_tables.append(add_missing_columns(df))

# 3. Amount mismatches
df = pd.read_csv(files["amount_mismatches"])
df["exception_type"] = "Amount mismatch"
df["date"] = df["bank_transaction_date"]
df["voucher_id"] = df["ledger_voucher_id"]
df["exception_priority"] = "High"
df["recommended_action"] = "Compare bank amount and ledger amount; correct discrepancy"
df["source_file"] = files["amount_mismatches"].name
all_exception_tables.append(add_missing_columns(df))

# 4. Missing vouchers
df = pd.read_csv(files["missing_vouchers"])
df["exception_type"] = "Missing voucher"
df["date"] = None
df["bank_amount"] = None
df["amount_difference"] = None
df["exception_priority"] = "Medium"
df["recommended_action"] = "Request missing voucher or supporting document"
df["source_file"] = files["missing_vouchers"].name
all_exception_tables.append(add_missing_columns(df))

# 5. Duplicate ledger entries
df = pd.read_csv(files["duplicate_ledger_entries"])
df["exception_type"] = "Duplicate ledger entry"
df["ledger_id"] = df["ledger_ids"]
df["date"] = None
df["ledger_date"] = None
df["account_id"] = None
df["account_name"] = None
df["department"] = None
df["transaction_type"] = None
df["ledger_category"] = None
df["direction"] = None
df["bank_amount"] = None
df["ledger_amount"] = df["total_ledger_amount"]
df["amount_difference"] = None
df["voucher_id"] = None
df["posted_status"] = None
df["review_status"] = None
df["exception_priority"] = "High"
df["recommended_action"] = "Review duplicate ledger records and remove duplicate if necessary"
df["source_file"] = files["duplicate_ledger_entries"].name
all_exception_tables.append(add_missing_columns(df))

# 6. Review exceptions
df = pd.read_csv(files["review_exceptions"])
df["exception_type"] = "Review exception"
df["date"] = None
df["bank_amount"] = None
df["amount_difference"] = None
df["exception_priority"] = "Medium"
df["recommended_action"] = "Complete posting review or second-level approval"
df["source_file"] = files["review_exceptions"].name
all_exception_tables.append(add_missing_columns(df))

# Combine all exception tables
all_exceptions = pd.concat(all_exception_tables, ignore_index=True)

# Add exception ID
all_exceptions.insert(
    0,
    "exception_id",
    [f"E{i+1:05d}" for i in range(len(all_exceptions))]
)

# Create a simple amount field for Tableau
all_exceptions["display_amount"] = all_exceptions["bank_amount"].fillna(all_exceptions["ledger_amount"]).fillna(0)

# Create a severity score for sorting
priority_score_map = {
    "High": 3,
    "Medium": 2,
    "Low": 1
}

all_exceptions["priority_score"] = all_exceptions["exception_priority"].map(priority_score_map)

# Export full Tableau-ready exception table
output_path = DATA_DIR / "all_reconciliation_exceptions.csv"
all_exceptions.to_csv(output_path, index=False, encoding="utf-8-sig")

# Create summary table for Tableau overview
summary = (
    all_exceptions
    .groupby(["exception_type", "exception_priority"])
    .agg(
        exception_count=("exception_id", "count"),
        total_display_amount=("display_amount", "sum")
    )
    .reset_index()
    .sort_values(by=["exception_priority", "exception_count"], ascending=[True, False])
)

summary_path = DATA_DIR / "tableau_exception_summary.csv"
summary.to_csv(summary_path, index=False, encoding="utf-8-sig")

print("Tableau-ready exception dataset created successfully.")
print(f"Full exception table saved to: {output_path}")
print(f"Summary table saved to: {summary_path}")
print()
print("Total exceptions:", len(all_exceptions))
print()
print("Exception summary:")
print(summary)