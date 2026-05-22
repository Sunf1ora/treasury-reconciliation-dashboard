# Treasury & Regulatory Reporting / Bank Reconciliation Dashboard

This project simulates a treasury operations and regulatory reporting environment involving multiple bank accounts, budget execution payments, non-tax revenue transactions, off-budget fund transfers, ledger records, voucher verification and payment exception investigation.

The project is inspired by my professional experience in public-sector treasury operations, financial reporting, audit support, internal controls, bank reconciliation and cross-departmental financial data coordination.

All data used in this project is simulated. No confidential, real government, bank, audit, voucher, department or account data is used.

## Tools

- Python
- pandas
- SQL
- Tableau Public
- Excel

## Planned Outputs

- Simulated bank account data
- Simulated transaction records
- Simulated ledger entries
- Exception monitoring table
- Bank reconciliation analysis
- Tableau dashboard
- English project summary

## Day 1 Log

Today I created the project folder structure and tested the Python environment using Google Colab. I imported pandas and numpy, created a small simulated bank account table, and exported it as a CSV file.

The purpose of this first step is to confirm that the technical environment is ready before generating the full simulated treasury dataset.

## Day 2 Log

Today I created a simulated bank account dataset for the treasury reconciliation project. The dataset contains 13 fictional bank accounts with account IDs, account names, bank names, account types, opening balances, currency, status and review risk levels.

The account types include treasury, budget payment, non-tax revenue, off-budget fund, special fund, temporary holding, inter-fund transfer, audit adjustment and year-end settlement accounts. These categories are designed to reflect common treasury operations and reporting scenarios while using only simulated data.

The output file is saved as `data/bank_accounts.csv`.

## Day 3 Log

Today I generated a simulated transaction dataset for the treasury reconciliation project. The dataset covers 12 months of fictional bank statement transactions, including budget execution payments, non-tax revenue collections, off-budget fund transfers, project fund payments, refunds, temporary holding transactions, inter-fund transfers, audit adjustments and year-end settlements.

Each transaction includes a transaction ID, date, month, account ID, account name, bank name, department, transaction type, inflow/outflow direction, amount, voucher ID, description, creator and data source. The output file is saved as `data/transactions.csv`.

This dataset will be used in later steps to create ledger entries, identify reconciliation differences and build Tableau dashboards for treasury reporting and payment exception monitoring.

## Day 3 Python Notes

Today I learned that:

- `pd.read_csv()` is used to read a CSV file.
- `pd.date_range()` can create a date range.
- `np.random.choice()` can randomly select one value from a list.
- `np.random.randint()` can generate random numbers.
- A `for` loop can repeat the same process many times.
- `.groupby()` works like a pivot table in Excel.
- `.to_csv()` exports a DataFrame to a CSV file.

Business meaning:
The script simulates 12 months of bank statement transactions for treasury operations, including budget payments, non-tax revenue, fund transfers, refunds, audit adjustments and year-end settlement transactions.

## Day 4 Log

Today I generated a simulated ledger entry dataset based on the bank statement transaction data created on Day 3. Each ledger entry is linked to a transaction ID and includes ledger date, transaction date, account ID, department, voucher ID, ledger category, transaction type, direction, ledger amount, debit amount, credit amount, posted status and review status.

The ledger categories include budget expenditure, non-tax revenue, off-budget fund transfer, project fund expenditure, refund and reversal, temporary holding, inter-fund transfer, audit adjustment and year-end settlement.

This dataset represents the accounting or internal ledger side of the reconciliation process. It will later be compared with the bank statement transaction data to identify missing records, amount mismatches, delayed postings, pending items and review exceptions.

The output file is saved as `data/ledger_entries.csv`.

On Day 4, I kept the original ledger generation script unchanged to maintain a clean baseline ledger dataset. Optional practice exercises were not applied so that later reconciliation differences can be introduced in a controlled way.

## Day 5 Log

Today I created controlled reconciliation exceptions based on the clean transaction and ledger datasets. The purpose of this step is to simulate realistic treasury reconciliation issues that may occur between bank statement records and internal ledger records.

The exception types include missing ledger entries, extra ledger entries, amount mismatches, missing voucher IDs, duplicate ledger entries and pending review items. These scenarios are designed to reflect common reconciliation and internal control challenges in treasury operations and financial reporting.

Two output files were created: `data/ledger_entries_with_exceptions.csv` and `data/manual_exception_log.csv`. The first file represents the ledger dataset containing intentionally introduced exceptions, while the second file documents the exception type, affected transaction ID or ledger ID, description and expected detection method.

These files will be used in later steps to write SQL reconciliation checks and build an exception monitoring dashboard.

## Day 6 Log

Today I loaded the simulated treasury datasets into a SQLite database and wrote SQL reconciliation checks to identify exceptions between bank statement transactions and internal ledger records.

The SQL checks covered six types of reconciliation issues: bank transactions missing in the ledger, extra ledger entries without corresponding bank transactions, amount mismatches, missing voucher IDs, duplicate ledger entries and pending or not-reviewed ledger items.

The output files include individual SQL exception result tables and a summary file: `data/sql_reconciliation_summary.csv`. These results will be used in later steps to build Tableau dashboards for exception monitoring, reconciliation review and internal control reporting.

This step helped translate treasury reconciliation logic into SQL-based data checks, which is directly relevant to finance operations, reporting, risk controls and audit support roles.

The SQL checks produced separate exception result tables for missing ledger records, extra ledger records, amount mismatches, missing vouchers, duplicate ledger entries and review exceptions. These outputs create an audit trail for reconciliation review and will be used as Tableau dashboard data sources in the next stage.