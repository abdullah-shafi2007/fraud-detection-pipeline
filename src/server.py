from fastapi import FastAPI

from src.schemas import Transaction


app = FastAPI(
    title="Fraud Detection API",
    version="0.1.0"
)


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/transactions", status_code=200)
def receive_transaction(transaction: Transaction):

    print(transaction.model_dump(mode="json"))

    return {
        "status": "received",
        "transaction_id": str(transaction.transaction_id)
    }