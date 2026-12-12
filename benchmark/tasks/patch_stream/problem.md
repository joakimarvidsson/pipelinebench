# Merge sparse changes without losing unchanged fields

Apply patches to an initial flat state in delivery order. An omitted field retains its
value. A null value removes the field if present. For a replayed patch ID only the first
payload applies. Each patch is [id, fields]. Return the final state.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
