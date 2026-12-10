
-- Wiremit Transfer Service Database Schema

-- 1. Customers table
CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE
);

-- 2. Recipients table
CREATE TABLE IF NOT EXISTS recipients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER NOT NULL,
    name TEXT NOT NULL,
    account_number TEXT NOT NULL,

    FOREIGN KEY (customer_id)
        REFERENCES customers(id),

    UNIQUE (id, customer_id)
);

-- 3. Transfers table
CREATE TABLE IF NOT EXISTS transfers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER NOT NULL,
    recipient_id INTEGER NOT NULL,

    amount_cents INTEGER NOT NULL,
    fee_cents INTEGER NOT NULL,
    total_cents INTEGER NOT NULL,

    status TEXT NOT NULL DEFAULT 'PENDING',
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (customer_id)
        REFERENCES customers(id),

    FOREIGN KEY (recipient_id, customer_id)
        REFERENCES recipients(id, customer_id),

    CHECK (amount_cents BETWEEN 1000 AND 100000),
    CHECK (fee_cents >= 0),
    CHECK (total_cents = amount_cents + fee_cents),

    CHECK (
        status IN (
            'PENDING',
            'PAID',
            'FAILED',
            'CANCELLED'
        )
    )
);
