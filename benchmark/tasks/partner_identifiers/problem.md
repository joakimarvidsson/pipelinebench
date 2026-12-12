# Preserve opaque partner account identifiers

Each partner ID is a text string. Trim whitespace at the ends. Accept only exactly five
ASCII digits. Return valid trimmed strings and null for each invalid ID, retaining order.
Leading zeroes are significant.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
