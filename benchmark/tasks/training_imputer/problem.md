# Fit a missing-value imputer on training rows

Training and validation rows are equal-width numeric arrays. Missing values are null.
Return validation rows with nulls filled from column medians of observed training values
only. All-null training columns use zero. Preserve observed validation values, including
zero. There is at least one training row.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
