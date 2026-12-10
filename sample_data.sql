
-- Wiremit Transfer Service Sample Transfer Data
-- Run this file once after creating the database tables.

INSERT INTO transfers
(customer_id, recipient_id, amount_cents, fee_cents,
 total_cents, status, created_at)
VALUES

-- Customer 1: Tendai Moyo
(
    (SELECT id FROM customers WHERE email = 'tendai@example.com'),
    (SELECT id FROM recipients WHERE account_number = 'ACC10001'),
    10000, 300, 10300, 'PENDING',
    datetime('now', '-3 hours')
),
(
    (SELECT id FROM customers WHERE email = 'tendai@example.com'),
    (SELECT id FROM recipients WHERE account_number = 'ACC10002'),
    5000, 200, 5200, 'PAID',
    datetime('now', '-2 days')
),
(
    (SELECT id FROM customers WHERE email = 'tendai@example.com'),
    (SELECT id FROM recipients WHERE account_number = 'ACC10001'),
    20000, 600, 20600, 'FAILED',
    datetime('now', '-1 day')
),
(
    (SELECT id FROM customers WHERE email = 'tendai@example.com'),
    (SELECT id FROM recipients WHERE account_number = 'ACC10002'),
    15000, 450, 15450, 'PENDING',
    datetime('now', '-2 hours')
),

-- Customer 2: Rudo Ncube
(
    (SELECT id FROM customers WHERE email = 'rudo@example.com'),
    (SELECT id FROM recipients WHERE account_number = 'ACC20001'),
    1000, 200, 1200, 'PAID',
    datetime('now', '-5 days')
),
(
    (SELECT id FROM customers WHERE email = 'rudo@example.com'),
    (SELECT id FROM recipients WHERE account_number = 'ACC20001'),
    30000, 900, 30900, 'PENDING',
    datetime('now', '-30 minutes')
),
(
    (SELECT id FROM customers WHERE email = 'rudo@example.com'),
    (SELECT id FROM recipients WHERE account_number = 'ACC20001'),
    25000, 750, 25750, 'CANCELLED',
    datetime('now', '-4 days')
),
(
    (SELECT id FROM customers WHERE email = 'rudo@example.com'),
    (SELECT id FROM recipients WHERE account_number = 'ACC20001'),
    8000, 240, 8240, 'FAILED',
    datetime('now', '-6 days')
),
(
    (SELECT id FROM customers WHERE email = 'rudo@example.com'),
    (SELECT id FROM recipients WHERE account_number = 'ACC20001'),
    12000, 360, 12360, 'PAID',
    datetime('now', '-7 days')
),
(
    (SELECT id FROM customers WHERE email = 'rudo@example.com'),
    (SELECT id FROM recipients WHERE account_number = 'ACC20001'),
    40000, 1200, 41200, 'PENDING',
    datetime('now', '-90 minutes')
);

