from fastapi import FastAPI
from src.database import insert_transaction
from src.schemas import Transaction
import logging
import psycopg
from fastapi import HTTPException
from src.database import insert_transaction
from uuid import UUID
from src.database import get_transaction
from fastapi import Query
from src.database import get_customer_transactions

logger = logging.getLogger(__name__)


app = FastAPI(
    title="Fraud Detection API",
    version="0.1.0"
)


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/transactions", status_code=201)
def receive_transaction(transaction: Transaction):

    try:
        saved_id = insert_transaction(
            transaction.model_dump()
        )

    except psycopg.errors.UniqueViolation:
        raise HTTPException(
            status_code=409,
            detail="Transaction ID already exists"
        )

    except (
        psycopg.errors.CheckViolation,
        psycopg.errors.NotNullViolation,
        psycopg.DataError
    ):
        raise HTTPException(
            status_code=422,
            detail="Transaction violates database requirements"
        )

    except psycopg.OperationalError as exc:
        logger.error(
            "Database connection failure: %s",
            type(exc).__name__
        )

        raise HTTPException(
            status_code=503,
            detail="Database temporarily unavailable"
        )

    except psycopg.Error as exc:
        logger.error(
            "Database operation failed: %s",
            type(exc).__name__
        )

        raise HTTPException(
            status_code=500,
            detail="Database operation failed"
        )

    return {
        "status": "stored",
        "transaction_id": saved_id
    }



@app.get("/transactions/{transaction_id}")
def retrieve_transaction(transaction_id: UUID):

    result = get_transaction(str(transaction_id))

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Transaction not found"
        )

    result["amount"] = str(result["amount"])

    return result


@app.get("/customers/{customer_id}/transactions")
def retrieve_customer_history(
    customer_id: int,
    limit: int = Query(default=50, ge=1, le=100)
):

    transactions = get_customer_transactions(
        customer_id,
        limit
    )

    for transaction in transactions:
        transaction["amount"] = str(
            transaction["amount"]
        )

    return transactions