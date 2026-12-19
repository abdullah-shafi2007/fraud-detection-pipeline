from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, Field


class Transaction(BaseModel):
    transaction_id: UUID
    customer_id: int | str
    merchant_id: int | str
    amount: float = Field(gt=0)
    currency: str = Field(min_length=3, max_length=3)
    merchant_category: str
    country: str = Field(min_length=2, max_length=2)
    timestamp: datetime