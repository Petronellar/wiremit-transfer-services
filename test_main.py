
import pytest
from fastapi.testclient import TestClient

import database
from main import app


@pytest.fixture
def client(tmp_path, monkeypatch):
    # Use a separate database for testing
    test_database = tmp_path / "test_wiremit.db"

    monkeypatch.setattr(
        database,
        "DATABASE_NAME",
        str(test_database)
    )

    database.create_tables()

    connection = database.get_connection()

    # Add a test customer
    connection.execute(
        "INSERT INTO customers (name, email) VALUES (?, ?)",
        ("Test Customer", "test@example.com")
    )

    customer = connection.execute(
        "SELECT id FROM customers WHERE email = ?",
        ("test@example.com",)
    ).fetchone()

    # Add a recipient belonging to that customer
    connection.execute(
        """INSERT INTO recipients
           (customer_id, name, account_number)
           VALUES (?, ?, ?)""",
        (customer["id"], "Test Recipient", "TEST001")
    )

    recipient = connection.execute(
        "SELECT id FROM recipients WHERE account_number = ?",
        ("TEST001",)
    ).fetchone()

    connection.commit()
    connection.close()

    with TestClient(app) as test_client:
        yield test_client


def test_health_check(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_valid_transfer(client):
    response = client.post(
        "/transfers",
        json={
            "customerId": 1,
            "recipientId": 1,
            "amount": 100
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["amount"] == 100.0
    assert data["fee"] == 3.0
    assert data["total"] == 103.0
    assert data["status"] == "PENDING"


def test_reject_transfer_below_minimum(client):
    response = client.post(
        "/transfers",
        json={
            "customerId": 1,
            "recipientId": 1,
            "amount": 5
        }
    )

    assert response.status_code == 400
