# Quarantine conflicting identity mappings

Each row contains [external_id, account]. Normalize external IDs by stripping surrounding
whitespace and applying Unicode casefold. Ignore blanks. Emit a sorted list of normalized
IDs linked to multiple distinct accounts.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
