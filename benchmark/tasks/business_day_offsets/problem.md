# Bucket transactions by a local trading day

Each ISO-8601 timestamp includes an explicit numeric UTC offset. In its own local offset
the business day starts at 04:00 inclusive. Return business dates as YYYY-MM-DD in input
order. Calendar arithmetic follows the supplied fixed offset.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
