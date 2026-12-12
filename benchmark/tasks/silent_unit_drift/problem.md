# Reconcile mixed currency units during migration

A billing feed is migrating from amount (USD text, optional minus, ASCII digits and
optional one or two decimal places) to amount_cents (JSON integer, excluding booleans).
Each row has a unique id. Require at least one amount field. If both fields are present,
both must be valid and agree exactly. Reject explicit nulls, malformed values, rounding
and conflicts. Ignore unknown fields. Return an object with accepted ([id, signed cents]
pairs) and rejected (ids) arrays, both in source order. Inputs fit signed 64-bit cents.

Edit only `starter/pipeline.py`. Keep the JSON command-line interface and the
`transform(data)` function. Read `seed_data/example.json` for a sample input.
Run `python -m pytest tests` for the public check. Evaluation uses further inputs.
