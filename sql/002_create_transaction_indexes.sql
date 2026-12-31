CREATE INDEX IF NOT EXISTS idx_transactions_customer_timestamp
ON public.transactions (customer_id, timestamp);