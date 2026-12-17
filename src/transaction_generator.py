import random
from datetime import datetime, timezone
from uuid import uuid4


#categories for merchant
MERCHANT_CATEGORIES = [
    "groceries",
    "electronics",
    "restaurants",
    "travel",
    "clothing",
    "entertainment"
]

#countries to be used
COUNTRIES = [
    "US",
    "CA",
    "GB",
    "DE",
    "JP"
]


def generate_transaction():
    transaction = {
        "transaction_id": str(uuid4()), #makes transaction collisions unlikely
        "customer_id": random.randint(1, 1000), #random ids for merchant customer etc
        "merchant_id": random.randint(1, 100),
        "amount": random.randint(100, 250000) / 100,
        "currency": "USD",
        "merchant_category": random.choice(#choose cat and country at random
            MERCHANT_CATEGORIES
        ),
        "country": random.choice(COUNTRIES),
        "timestamp": datetime.now(
            timezone.utc#get time rn according to UTC
        ).isoformat() #to a string
    }

    return transaction