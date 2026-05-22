import pandas as pd
import numpy as np
from pathlib import Path

# ------------------------------------------------------------
# Project 1 Day 3
# Generate simulated transaction data for a treasury operations project
# All data is fictional and does not contain real government, bank, or account information.
# ------------------------------------------------------------

# Set random seed so results are reproducible
np.random.seed(42)

# Set project paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

# Read bank account data from Day 2
accounts_path = DATA_DIR / "bank_accounts.csv"
bank_accounts = pd.read_csv(accounts_path)

# Define simulated departments
departments = [
    "Education Department",
    "Health Department",
    "Infrastructure Department",
    "Social Security Department",
    "Urban Management Department",
    "Agriculture Department",
    "Culture and Tourism Department",
    "Environmental Protection Department",
    "Finance Bureau Internal Unit",
    "Emergency Management Department",
    "Community Services Department",
    "Transport Department"
]

# Define transaction types and their normal direction
transaction_type_rules = {
    "budget_execution_payment": "outflow",
    "non_tax_revenue_collection": "inflow",
    "off_budget_fund_transfer": "mixed",
    "project_fund_payment": "outflow",
    "refund": "inflow",
    "temporary_holding": "inflow",
    "inter_fund_transfer": "mixed",
    "audit_adjustment": "mixed",
    "year_end_settlement": "mixed"
}

# Generate dates across 12 months
dates = pd.date_range(start="2025-01-01", end="2025-12-31", freq="D")

# Generate simulated transactions
records = []
transaction_counter = 1
voucher_counter = 1

for month in range(1, 13):
    # Monthly transaction volume: more transactions at quarter-end and year-end
    if month in [3, 6, 9]:
        n_transactions = np.random.randint(70, 95)
    elif month == 12:
        n_transactions = np.random.randint(100, 130)
    else:
        n_transactions = np.random.randint(45, 70)

    month_dates = dates[dates.month == month]

    for _ in range(n_transactions):
        account = bank_accounts.sample(1).iloc[0]
        transaction_type = np.random.choice(
            list(transaction_type_rules.keys()),
            p=[0.28, 0.16, 0.10, 0.14, 0.08, 0.07, 0.08, 0.04, 0.05]
        )

        rule_direction = transaction_type_rules[transaction_type]

        if rule_direction == "mixed":
            direction = np.random.choice(["inflow", "outflow"], p=[0.45, 0.55])
        else:
            direction = rule_direction

        # Generate amount by transaction type
        if transaction_type == "budget_execution_payment":
            amount = np.random.randint(20_000, 350_000)
        elif transaction_type == "non_tax_revenue_collection":
            amount = np.random.randint(5_000, 180_000)
        elif transaction_type == "off_budget_fund_transfer":
            amount = np.random.randint(30_000, 500_000)
        elif transaction_type == "project_fund_payment":
            amount = np.random.randint(50_000, 800_000)
        elif transaction_type == "refund":
            amount = np.random.randint(2_000, 80_000)
        elif transaction_type == "temporary_holding":
            amount = np.random.randint(10_000, 250_000)
        elif transaction_type == "inter_fund_transfer":
            amount = np.random.randint(20_000, 600_000)
        elif transaction_type == "audit_adjustment":
            amount = np.random.randint(1_000, 120_000)
        else:  # year_end_settlement
            amount = np.random.randint(30_000, 700_000)

        transaction_date = np.random.choice(month_dates)

        department = np.random.choice(departments)

        transaction_id = f"T{transaction_counter:06d}"
        voucher_id = f"V{voucher_counter:06d}"

        records.append({
            "transaction_id": transaction_id,
            "date": transaction_date,
            "month": month,
            "account_id": account["account_id"],
            "account_name": account["account_name"],
            "bank_name": account["bank_name"],
            "department": department,
            "transaction_type": transaction_type,
            "direction": direction,
            "amount": amount,
            "voucher_id": voucher_id,
            "description": f"Simulated {transaction_type.replace('_', ' ')} for {department}",
            "created_by": "simulated_system",
            "data_source": "bank_statement"
        })

        transaction_counter += 1
        voucher_counter += 1

# Convert to DataFrame
transactions = pd.DataFrame(records)

# Sort transactions by date
transactions = transactions.sort_values(by=["date", "transaction_id"]).reset_index(drop=True)

# Format date as YYYY-MM-DD
transactions["date"] = pd.to_datetime(transactions["date"]).dt.strftime("%Y-%m-%d")

# Export to CSV
output_path = DATA_DIR / "transactions.csv"
transactions.to_csv(output_path, index=False, encoding="utf-8-sig")

print("transactions.csv has been created successfully.")
print(f"File saved to: {output_path}")
print()
print("Number of transactions:", len(transactions))
print()
print("Preview:")
print(transactions.head(10))

print()
print("Transaction type summary:")
print(transactions.groupby(["transaction_type", "direction"])["amount"].agg(["count", "sum"]).reset_index())