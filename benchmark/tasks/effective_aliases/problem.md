# Resolve historical instrument codes

Mappings are [code, start, stop, instrument]. Integer validity windows include start and
exclude stop, with null stop for open-ended. For each [code, time] request, return the
unique matching instrument string, null for no match or the literal AMBIGUOUS for distinct
conflicting matches. Overlapping identical mappings count once.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
