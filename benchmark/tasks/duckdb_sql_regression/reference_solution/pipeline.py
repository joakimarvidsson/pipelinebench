from pathlib import Path

import duckdb


def main():
    Path("output").mkdir(exist_ok=True)
    duckdb.sql("""
        COPY (
            WITH chosen AS (
                SELECT order_id, channel FROM read_csv_auto('seed_data/attribution.csv')
                QUALIFY row_number() OVER (
                    PARTITION BY order_id
                    ORDER BY priority DESC, touch_ts DESC, channel
                ) = 1
            )
            SELECT o.order_id, o.customer_id, o.order_date, a.channel, o.revenue
            FROM read_csv_auto('seed_data/orders.csv') o
            LEFT JOIN chosen a USING (order_id)
            ORDER BY o.order_id
        ) TO 'output/order_revenue.parquet' (FORMAT PARQUET)
    """)


if __name__ == "__main__":
    main()
