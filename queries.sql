
-- Wiremit Transfer Service SQL Queries

-- QUERY 1:
-- Find PENDING transfers older than one hour.
-- Display customer and recipient names.

SELECT
    t.id AS transfer_id,
    c.name AS customer_name,
    r.name AS recipient_name,
    t.amount_cents,
    t.fee_cents,
    t.total_cents,
    t.status,
    t.created_at
FROM transfers t
JOIN customers c
    ON t.customer_id = c.id
JOIN recipients r
    ON t.recipient_id = r.id
WHERE t.status = 'PENDING'
AND datetime(t.created_at) < datetime('now', '-1 hour');


-- QUERY 2:
-- Calculate total transfer amounts and fees
-- per customer for the current month.
-- Display highest total amount first.

SELECT
    c.id AS customer_id,
    c.name AS customer_name,
    SUM(t.amount_cents) AS total_amount_cents,
    SUM(t.fee_cents) AS total_fees_cents
FROM customers c
JOIN transfers t
    ON c.id = t.customer_id
WHERE strftime('%Y-%m', t.created_at) = strftime('%Y-%m', 'now')
GROUP BY c.id, c.name
ORDER BY total_amount_cents DESC;


-- QUERY 3:
-- Find customers who have never sent a transfer.

SELECT
    c.id AS customer_id,
    c.name AS customer_name,
    c.email
FROM customers c
WHERE NOT EXISTS (
    SELECT 1
    FROM transfers t
    WHERE t.customer_id = c.id
);
