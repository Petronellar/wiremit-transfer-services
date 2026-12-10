
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from decimal import Decimal, ROUND_HALF_UP

from database import get_connection, initialize_database
from fees import calculate_fee

app = FastAPI(title="Wiremit Transfer Service")

initialize_database()


# Request body for creating a transfer
class TransferRequest(BaseModel):
    customerId: int
    recipientId: int
    amount: float


# Convert cents into USD
def cents_to_usd(cents):
    return float(Decimal(cents) / Decimal(100))


# Format transfer details
def format_transfer(transfer):
    return {
        "id": transfer["id"],
        "customerId": transfer["customer_id"],
        "recipientId": transfer["recipient_id"],
        "amount": cents_to_usd(transfer["amount_cents"]),
        "fee": cents_to_usd(transfer["fee_cents"]),
        "total": cents_to_usd(transfer["total_cents"]),
        "status": transfer["status"],
        "createdAt": transfer["created_at"]
    }


# 1. Health check
@app.get("/health")
def health_check():
    try:
        connection = get_connection()
        connection.execute("SELECT 1")
        connection.close()
        return {"status": "ok"}

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Database is unavailable"
        )


# 2. Create a transfer
@app.post("/transfers", status_code=status.HTTP_201_CREATED)
def create_transfer(request: TransferRequest):

    try:
        amount_decimal = Decimal(str(request.amount))

        if not amount_decimal.is_finite():
            raise ValueError()

        amount_cents = int(
            (amount_decimal * 100).quantize(
                Decimal("1"),
                rounding=ROUND_HALF_UP
            )
        )

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Invalid transfer amount"
        )

    if amount_cents < 1000 or amount_cents > 100000:
        raise HTTPException(
            status_code=400,
            detail="Transfer amount must be between $10 and $1,000"
        )

    connection = get_connection()

    customer = connection.execute(
        "SELECT id FROM customers WHERE id = ?",
        (request.customerId,)
    ).fetchone()

    if not customer:
        connection.close()
        raise HTTPException(
            status_code=400,
            detail="Customer does not exist"
        )

    recipient = connection.execute(
        """SELECT id FROM recipients
           WHERE id = ? AND customer_id = ?""",
        (request.recipientId, request.customerId)
    ).fetchone()

    if not recipient:
        connection.close()
        raise HTTPException(
            status_code=400,
            detail="Recipient does not belong to this customer"
        )

    fee_cents = calculate_fee(amount_cents)
    total_cents = amount_cents + fee_cents

    cursor = connection.execute(
        """INSERT INTO transfers
           (customer_id, recipient_id, amount_cents,
            fee_cents, total_cents, status)
           VALUES (?, ?, ?, ?, ?, 'PENDING')""",
        (
            request.customerId,
            request.recipientId,
            amount_cents,
            fee_cents,
            total_cents
        )
    )

    transfer_id = cursor.lastrowid
    connection.commit()

    transfer = connection.execute(
        "SELECT * FROM transfers WHERE id = ?",
        (transfer_id,)
    ).fetchone()

    result = format_transfer(transfer)
    connection.close()

    return result


# 3. Get one transfer
@app.get("/transfers/{transfer_id}")
def get_transfer(transfer_id: int):

    connection = get_connection()

    transfer = connection.execute(
        "SELECT * FROM transfers WHERE id = ?",
        (transfer_id,)
    ).fetchone()

    connection.close()

    if not transfer:
        raise HTTPException(
            status_code=404,
            detail="Transfer not found"
        )

    return format_transfer(transfer)


# 4. Cancel a pending transfer
@app.patch("/transfers/{transfer_id}/cancel")
def cancel_transfer(transfer_id: int):

    connection = get_connection()

    transfer = connection.execute(
        "SELECT * FROM transfers WHERE id = ?",
        (transfer_id,)
    ).fetchone()

    if not transfer:
        connection.close()
        raise HTTPException(
            status_code=404,
            detail="Transfer not found"
        )

    if transfer["status"] != "PENDING":
        connection.close()
        raise HTTPException(
            status_code=409,
            detail="Only pending transfers can be cancelled"
        )

    connection.execute(
        "UPDATE transfers SET status = 'CANCELLED' WHERE id = ?",
        (transfer_id,)
    )

    connection.commit()

    updated_transfer = connection.execute(
        "SELECT * FROM transfers WHERE id = ?",
        (transfer_id,)
    ).fetchone()

    result = format_transfer(updated_transfer)
    connection.close()

    return result


# 5. List customer transfers with optional status filter
@app.get("/customers/{customer_id}/transfers")
def get_customer_transfers(
    customer_id: int,
    status: str = None
):

    connection = get_connection()

    customer = connection.execute(
        "SELECT id FROM customers WHERE id = ?",
        (customer_id,)
    ).fetchone()

    if not customer:
        connection.close()
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    query = """
        SELECT * FROM transfers
        WHERE customer_id = ?
    """

    parameters = [customer_id]

    if status:
        allowed_statuses = [
            "PENDING", "PAID", "FAILED", "CANCELLED"
        ]

        if status not in allowed_statuses:
            connection.close()
            raise HTTPException(
                status_code=400,
                detail="Invalid transfer status"
            )

        query += " AND status = ?"
        parameters.append(status)

    query += " ORDER BY created_at DESC, id DESC"

    transfers = connection.execute(
        query,
        parameters
    ).fetchall()

    connection.close()

    return [
        format_transfer(transfer)
        for transfer in transfers
    ]
