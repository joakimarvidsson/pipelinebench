# Recover quoted supplier fields

Each supplier string is one CSV record with commas, double-quoted fields and doubled
quotes. Return two-field rows as [SKU, label] preserving whitespace and empty labels.
Ignore records of other widths. Records have valid CSV syntax.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
