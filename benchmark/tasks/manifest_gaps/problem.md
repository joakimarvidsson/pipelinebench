# Detect missing and empty partitions

The expected list contains partition names in planned order. Received rows are [partition,
row_count]. Return expected partitions without a positive count, once per key in first
planned order. Ignore unplanned deliveries.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
