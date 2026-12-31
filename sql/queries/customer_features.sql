WITH customer_history AS (
    SELECT
        amount,
        timestamp
    FROM public.transactions
    WHERE customer_id = %(customer_id)s::INTEGER
    AND timestamp < %(as_of)s::TIMESTAMPTZ
),
customer_statistics AS (
    SELECT
        COUNT(*) AS historical_count,

        COUNT(*) FILTER (
            WHERE timestamp >=
                %(as_of)s::TIMESTAMPTZ
                - INTERVAL '5 minutes'
        ) AS transaction_count_5m,

        AVG(amount) AS historical_average,

        MAX(amount) AS historical_maximum,

        STDDEV_SAMP(amount) AS historical_stddev,

        MAX(timestamp) AS last_transaction_time

    FROM customer_history
)
SELECT
    historical_count,
    transaction_count_5m,
    historical_average,
    historical_maximum,
    historical_stddev,

    %(current_amount)s::NUMERIC
        / NULLIF(historical_average, 0)
        AS amount_ratio,

    (
        %(current_amount)s::NUMERIC
        - historical_average
    ) / NULLIF(historical_stddev, 0)
        AS standardized_amount,

    EXTRACT(
        EPOCH FROM (
            %(as_of)s::TIMESTAMPTZ
            - last_transaction_time
        )
    ) AS seconds_since_last_transaction

FROM customer_statistics;