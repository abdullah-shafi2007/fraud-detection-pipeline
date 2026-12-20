CREATE TABLE public.transactions (
    transaction_id UUID PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    merchant_id INTEGER NOT NULL,
    amount NUMERIC(12, 2) NOT NULL,
    currency VARCHAR(3) NOT NULL,
    merchant_category TEXT NOT NULL,
    country TEXT NOT NULL,
    timestamp TIMESTAMPTZ NOT NULL,

    CHECK (amount BETWEEN 0.01 AND 9999999999.99),
    CHECK (currency = 'USD')
);

