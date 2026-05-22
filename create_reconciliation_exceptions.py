import pandas as pd
import numpy as np
from pathlib import Path

# ------------------------------------------------------------
# Project 1 Day 5
# Create controlled reconciliation exceptions
# All data is fictional and does not contain real government, bank, or account information.
# ------------------------------------------------------------

np.random.seed(44)

# Set project paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

# Read base datasets
transactions_path = DATA_DIR / "transactions.csv"
ledger_entries_path = DATA_DIR / "ledger_entries.csv"

transactions = pd.read_csv(transactions_path)
ledger_entries = pd.read_csv(ledger_entries_path)

# Keep original clean copies
transactions_original = transactions.copy()
ledger_original = ledger_entries.copy()

# This list will record the exceptions we intentionally create
exception_log = []

# ------------------------------------------------------------
# 1. Missing in ledger
# Bank transaction exists, but corresponding ledger entry is removed.
# ------------------------------------------------------------

missing_in_ledger_ids = (
    transactions
    .sample(n=15, random_state=101)["transaction_id"]
    .tolist()
)

ledger_entries = ledger_entries[
    ~ledger_entries["transaction_id"].isin(missing_in_ledger_ids)
].copy()

for transaction_id in missing_in_ledger_ids:
    exception_log.append({
        "exception_type": "missing_in_ledger",
        "transaction_id": transaction_id,
        "ledger_id": None,
        "description": "Bank transaction exists but corresponding ledger entry was removed.",
        "expected_detection_method": "left join transactions to ledger_entries"
    })


# ------------------------------------------------------------
# 2. Amount mismatch
# Ledger amount differs from bank transaction amount.
# ------------------------------------------------------------

available_for_mismatch = ledger_entries[
    ~ledger_entries["transaction_id"].isin(missing_in_ledger_ids)
].sample(n=20, random_state=102)

for idx, row in available_for_mismatch.iterrows():
    original_amount = ledger_entries.loc[idx, "ledger_amount"]
    adjustment = np.random.choice([-1, 1]) * np.random.randint(500, 8000)
    new_amount = max(1, original_amount + adjustment)

    ledger_entries.loc[idx, "ledger_amount"] = new_amount

    # Recalculate debit/credit based on direction
    if ledger_entries.loc[idx, "direction"] == "inflow":
        ledger_entries.loc[idx, "debit_amount"] = new_amount
        ledger_entries.loc[idx, "credit_amount"] = 0
    else:
        ledger_entries.loc[idx, "debit_amount"] = 0
        ledger_entries.loc[idx, "credit_amount"] = new_amount

    exception_log.append({
        "exception_type": "amount_mismatch",
        "transaction_id": row["transaction_id"],
        "ledger_id": row["ledger_id"],
        "description": f"Ledger amount changed from {original_amount} to {new_amount}.",
        "expected_detection_method": "compare transaction amount with ledger amount"
    })


# ------------------------------------------------------------
# 3. Missing voucher
# Ledger entry exists but voucher ID is missing.
# ------------------------------------------------------------

available_for_missing_voucher = ledger_entries.sample(n=18, random_state=103)

for idx, row in available_for_missing_voucher.iterrows():
    original_voucher_id = ledger_entries.loc[idx, "voucher_id"]
    ledger_entries.loc[idx, "voucher_id"] = None

    exception_log.append({
        "exception_type": "missing_voucher",
        "transaction_id": row["transaction_id"],
        "ledger_id": row["ledger_id"],
        "description": f"Voucher ID removed. Original voucher ID was {original_voucher_id}.",
        "expected_detection_method": "filter ledger entries with missing voucher_id"
    })


# ------------------------------------------------------------
# 4. Duplicate ledger entry
# Same transaction appears more than once in ledger records.
# ------------------------------------------------------------

duplicate_rows = ledger_entries.sample(n=10, random_state=104).copy()

# Give duplicated rows new ledger IDs
max_ledger_number = (
    ledger_entries["ledger_id"]
    .str.replace("L", "", regex=False)
    .astype(int)
    .max()
)

new_ledger_ids = [
    f"L{max_ledger_number + i + 1:06d}" for i in range(len(duplicate_rows))
]

duplicate_rows["ledger_id"] = new_ledger_ids
duplicate_rows["review_status"] = "needs_second_review"
duplicate_rows["posted_status"] = "pending"

ledger_entries = pd.concat([ledger_entries, duplicate_rows], ignore_index=True)

for _, row in duplicate_rows.iterrows():
    exception_log.append({
        "exception_type": "duplicate_ledger_entry",
        "transaction_id": row["transaction_id"],
        "ledger_id": row["ledger_id"],
        "description": "A duplicate ledger entry was created for the same transaction ID.",
        "expected_detection_method": "group ledger entries by transaction_id and count duplicates"
    })


# ------------------------------------------------------------
# 5. Extra ledger entry
# Ledger entry exists but no corresponding bank transaction exists.
# ------------------------------------------------------------

extra_entries = ledger_original.sample(n=8, random_state=105).copy()

max_ledger_number = (
    ledger_entries["ledger_id"]
    .str.replace("L", "", regex=False)
    .astype(int)
    .max()
)

extra_entries["ledger_id"] = [
    f"L{max_ledger_number + i + 1:06d}" for i in range(len(extra_entries))
]

extra_entries["transaction_id"] = [
    f"TX_EXTRA_{i + 1:03d}" for i in range(len(extra_entries))
]

extra_entries["data_source"] = "ledger_system_extra"
extra_entries["review_status"] = "not_reviewed"

ledger_entries = pd.concat([ledger_entries, extra_entries], ignore_index=True)

for _, row in extra_entries.iterrows():
    exception_log.append({
        "exception_type": "extra_ledger_entry",
        "transaction_id": row["transaction_id"],
        "ledger_id": row["ledger_id"],
        "description": "Ledger entry exists but no corresponding bank transaction exists.",
        "expected_detection_method": "left join ledger_entries to transactions"
    })


# ------------------------------------------------------------
# 6. Review exception
# Ledger entry is pending or not reviewed.
# ------------------------------------------------------------

review_exception_rows = ledger_entries.sample(n=25, random_state=106)

for idx, row in review_exception_rows.iterrows():
    ledger_entries.loc[idx, "posted_status"] = "pending"
    ledger_entries.loc[idx, "review_status"] = "not_reviewed"

    exception_log.append({
        "exception_type": "review_exception",
        "transaction_id": row["transaction_id"],
        "ledger_id": row["ledger_id"],
        "description": "Ledger entry marked as pending and not reviewed.",
        "expected_detection_method": "filter pending or not_reviewed ledger entries"
    })


# ------------------------------------------------------------
# Final formatting and export
# ------------------------------------------------------------

ledger_entries = ledger_entries.sort_values(
    by=["transaction_date", "transaction_id", "ledger_id"]
).reset_index(drop=True)

exception_log_df = pd.DataFrame(exception_log)

ledger_output_path = DATA_DIR / "ledger_entries_with_exceptions.csv"
exception_log_path = DATA_DIR / "manual_exception_log.csv"

ledger_entries.to_csv(ledger_output_path, index=False, encoding="utf-8-sig")
exception_log_df.to_csv(exception_log_path, index=False, encoding="utf-8-sig")

print("ledger_entries_with_exceptions.csv has been created successfully.")
print(f"File saved to: {ledger_output_path}")
print()
print("manual_exception_log.csv has been created successfully.")
print(f"File saved to: {exception_log_path}")
print()

print("Original ledger entry count:", len(ledger_original))
print("New ledger entry count with exceptions:", len(ledger_entries))
print("Bank transaction count:", len(transactions))
print()

print("Exception log summary:")
print(exception_log_df["exception_type"].value_counts())

print()
print("Preview of exception log:")
print(exception_log_df.head(10))