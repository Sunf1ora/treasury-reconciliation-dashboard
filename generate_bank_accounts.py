import pandas as pd
import numpy as np
from pathlib import Path

# ------------------------------------------------------------
# Project 1 Day 2
# Generate simulated bank account data for a treasury operations project
# All data is fictional and does not contain real government, bank, or account information.
# ------------------------------------------------------------

# Set project paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

# Create 13 simulated bank accounts
bank_accounts = pd.DataFrame({
    "account_id": [
        "A001", "A002", "A003", "A004", "A005",
        "A006", "A007", "A008", "A009", "A010",
        "A011", "A012", "A013"
    ],
    "account_name": [
        "Treasury Main Account",
        "Budget Execution Payment Account",
        "Non-tax Revenue Collection Account",
        "Off-budget Fund Account",
        "Special Fund Account",
        "Social Security Transfer Account",
        "Education Fund Account",
        "Health Project Fund Account",
        "Infrastructure Payment Account",
        "Temporary Holding Account",
        "Inter-fund Transfer Account",
        "Audit Adjustment Account",
        "Year-end Settlement Account"
    ],
    "bank_name": [
        "Bank A", "Bank A", "Bank B", "Bank B", "Bank C",
        "Bank C", "Bank D", "Bank D", "Bank E", "Bank E",
        "Bank F", "Bank F", "Bank G"
    ],
    "account_type": [
        "treasury",
        "budget_payment",
        "non_tax_revenue",
        "off_budget",
        "special_fund",
        "transfer",
        "special_fund",
        "project_fund",
        "budget_payment",
        "temporary_holding",
        "inter_fund_transfer",
        "audit_adjustment",
        "year_end_settlement"
    ],
    "opening_balance": [
        1250000, 880000, 760000, 540000, 430000,
        620000, 390000, 510000, 970000, 210000,
        330000, 150000, 680000
    ],
    "currency": [
        "CNY", "CNY", "CNY", "CNY", "CNY",
        "CNY", "CNY", "CNY", "CNY", "CNY",
        "CNY", "CNY", "CNY"
    ],
    "status": [
        "active", "active", "active", "active", "active",
        "active", "active", "active", "active", "active",
        "active", "active", "active"
    ]
})

# Add a simple risk category based on account type
high_risk_types = ["temporary_holding", "audit_adjustment", "inter_fund_transfer", "off_budget"]

bank_accounts["risk_level"] = np.where(
    bank_accounts["account_type"].isin(high_risk_types),
    "higher_review_required",
    "normal_review"
)

# Export to CSV
output_path = DATA_DIR / "bank_accounts.csv"
bank_accounts.to_csv(output_path, index=False, encoding="utf-8-sig")

print("bank_accounts.csv has been created successfully.")
print(f"File saved to: {output_path}")
print()
print(bank_accounts)