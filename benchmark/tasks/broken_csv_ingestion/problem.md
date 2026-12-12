# Broken CSV ingestion

The customer ingestion pipeline reads monthly CSV exports from a legacy CRM and should write
`output/customers.parquet`.

The starter pipeline is intentionally brittle. Fix it so it handles mixed column casing, dates,
numeric strings with thousands separators, missing values, duplicate customer rows, and deterministic
output ordering.

Business expectation: keep one record per `customer_id`, prefer the most complete/latest record when
duplicates appear, and do not let malformed dates or missing emails crash the ingestion job.

Run:

```bash
python -m pytest tests
```

## Exact contract

Read all customers_*.csv files in filename order. Normalize spaces and hyphens in column names to underscores. Invalid dates sort before valid dates. Resolve duplicates by latest signup date, then highest lifetime value (missing = zero), then last occurrence. Dates use US order when ambiguous. Fill missing email with an empty string.
