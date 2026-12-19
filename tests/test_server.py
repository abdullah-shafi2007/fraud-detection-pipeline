from fastapi.testclient import TestClient

from src.server import app
from src.transaction_generator import generate_transaction


client = TestClient(app)


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_valid_transaction():
    transaction = generate_transaction()

    response = client.post(
        "/transactions",
        json=transaction
    )

    assert response.status_code == 200

    assert response.json()["status"] == "received"

    assert (
        response.json()["transaction_id"]
        == str(transaction["transaction_id"])
    )


def test_negative_amount():
    transaction = generate_transaction()
    transaction["amount"] = -100

    response = client.post(
        "/transactions",
        json=transaction
    )

    assert response.status_code == 422


def test_missing_amount():
    transaction = generate_transaction()
    del transaction["amount"]

    response = client.post(
        "/transactions",
        json=transaction
    )

    assert response.status_code == 422