-- ============================================================
-- Project 1 Day 6
-- Treasury Reconciliation SQL Checks
-- Tables:
--   transactions = simulated bank statement records
--   ledger_entries = simulated internal ledger records with exceptions
-- ============================================================


-- ------------------------------------------------------------
-- Check 1: Missing in ledger
-- Bank transactions that do not have corresponding ledger entries
-- ------------------------------------------------------------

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


-- ------------------------------------------------------------
-- Check 2: Extra ledger entries
-- Ledger entries that do not have corresponding bank transactions
-- ------------------------------------------------------------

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


-- ------------------------------------------------------------
-- Check 3: Amount mismatches
-- Bank transaction amount differs from ledger amount
-- ------------------------------------------------------------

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


-- ------------------------------------------------------------
-- Check 4: Missing vouchers
-- Ledger entries with missing or blank voucher IDs
-- ------------------------------------------------------------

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


-- ------------------------------------------------------------
-- Check 5: Duplicate ledger entries
-- Same transaction ID appears more than once in ledger
-- ------------------------------------------------------------

SELECT
    l.transaction_id,
    COUNT(*) AS ledger_entry_count,
    SUM(l.ledger_amount) AS total_ledger_amount,
    GROUP_CONCAT(l.ledger_id, ', ') AS ledger_ids
FROM ledger_entries l
GROUP BY l.transaction_id
HAVING COUNT(*) > 1;


-- ------------------------------------------------------------
-- Check 6: Review exceptions
-- Ledger entries pending posting or not reviewed
-- ------------------------------------------------------------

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