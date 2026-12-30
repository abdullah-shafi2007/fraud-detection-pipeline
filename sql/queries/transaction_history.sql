WITH historical_features AS (
    SELECT
        transaction_id,
        customer_id,
        merchant_id,
        amount,
        merchant_category,
        country,
        timestamp,

        COUNT(*) OVER history
            AS historical_count,

        AVG(amount) OVER history
            AS historical_average,

        MAX(amount) OVER history
            AS historical_maximum,

        STDDEV_SAMP(amount) OVER history
            AS historical_stddev,

        MAX(timestamp) OVER history
            AS last_transaction_time,

        COUNT(*) OVER recent
            AS transaction_count_5m

    FROM public.transactions

    WINDOW
        history AS (
            PARTITION BY customer_id
            ORDER BY timestamp
            RANGE BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
            EXCLUDE GROUP
        ),

        recent AS (
            PARTITION BY customer_id
            ORDER BY timestamp
            RANGE BETWEEN INTERVAL '5 minutes' PRECEDING
            AND CURRENT ROW
            EXCLUDE GROUP
        )
)
SELECT
    *,

    amount / NULLIF(historical_average, 0)
        AS amount_ratio,

    (amount - historical_average)
        / NULLIF(historical_stddev, 0)
        AS standardized_amount,

    EXTRACT(
        EPOCH FROM (
            timestamp - last_transaction_time
        )
    ) AS seconds_since_last_transaction

FROM historical_features
ORDER BY customer_id, timestamp, transaction_id;