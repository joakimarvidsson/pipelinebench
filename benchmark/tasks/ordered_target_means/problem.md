# Build strictly historical target encodings

Rows are [category, time, binary_outcome] with integer times in arbitrary order. Encode
each row as (sum of earlier outcomes in its category + 1) / (earlier count in category +
2). Round to six decimals with Python round. Contemporaneous outcomes must remain
invisible. Return values in original row order. Use a sorted sweep for up to 100,000 rows.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
