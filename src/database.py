import os
import psycopg
from decimal import Decimal
from dotenv import load_dotenv
from psycopg.rows import dict_row

load_dotenv()


def get_connection():
    return psycopg.connect(
        host=os.environ["DB_HOST"],
        port=int(os.environ["DB_PORT"]),
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        connect_timeout=5
    )


def insert_transaction(transaction):
    query = """
        INSERT INTO public.transactions (
            transaction_id,
            customer_id,
            merchant_id,
            amount,
            currency,
            merchant_category,
            country,
            timestamp
        )
        VALUES (
            %s::UUID,
            %s,
            %s,
            %s,
            %s,
            %s,
            %s,
            %s::TIMESTAMPTZ
        )
        RETURNING transaction_id;
    """

    parameters = (
        transaction["transaction_id"],
        transaction["customer_id"],
        transaction["merchant_id"],
        Decimal(str(transaction["amount"])),
        transaction["currency"],
        transaction["merchant_category"],
        transaction["country"],
        transaction["timestamp"]
    )

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, parameters)
            #should fetch the id
            saved_id = cur.fetchone()[0]

    return str(saved_id)


def get_transaction(transaction_id):
    query = """
        SELECT *
        FROM public.transactions
        WHERE transaction_id = %s::UUID;
    """

    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            cur.execute(query, (transaction_id,))
            return cur.fetchone()