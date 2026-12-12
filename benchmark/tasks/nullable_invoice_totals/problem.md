# Retain invoices awaiting a first payment

Nonempty rows are [invoice, payment_cents]. A null indicates a pending payment. Using
DuckDB return [invoice, count of settled payments, total paid] sorted by invoice. Unpaid
invoices have zero totals. Include zero and negative amounts.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
