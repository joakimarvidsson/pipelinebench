# Commit only contiguous source offsets

Per string partition, committed holds the last safe offset. Input batches contain
[partition, offset, success] acknowledgements. Save successful offsets beyond a gap for
later, ignore failed or stale acknowledgements, and advance each partition only across
consecutive successes. Emit an independent committed map per batch. All partition keys
exist initially.

Edit only `starter/pipeline.py`. Preserve the `transform(data)` API and the CLI that reads
`seed_data/example.json` and writes `output/result.json`. Run `python -m pytest tests` for
the visible case. Additional cases use the same contract with different inputs.
